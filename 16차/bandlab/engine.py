"""One-model-at-a-time fit ledger, durable forecasts, explicit same-contract restoration."""
from pathlib import Path
import hashlib,io,json,os,time,uuid
import numpy as np
from .plan import candidates,fit_jobs
from .workflow import resolve_job,materialize_job,select_candidates
from .models import fit_checkpointed,checkpoint_key
from datetime import datetime
import re
from baseline15.checkpoint import canonical,array_digest,guard_path

def atomic_json(path,value):
    path=guard_path(path);temporary=path.with_name(path.name+'.tmp.'+uuid.uuid4().hex)
    payload=json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)
    with temporary.open('x',encoding='utf8') as f:f.write(payload);f.flush();os.fsync(f.fileno())
    os.replace(temporary,path)

def read_control(path):
    try:
        s=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        return (s.get('status')=='running' and s.get('targets')==[] and s.get('intent') is None
                and not any(s.get(k) for k in ('paused','stop_requested','mirror_stop','recovery_required')))
    except (OSError,ValueError,TypeError,AttributeError):return False

def validate_resume(previous,current):
    if any(previous.get(k)!=current.get(k) for k in ('run_id','freeze_sha','runtime')):
        raise ValueError('Resume run/code/runtime identity mismatch')

def checked_packet(packet):
    dates=np.asarray(packet['target_indices']);origin=np.asarray(packet['origin_indices'])
    if dates.ndim!=1 or dates.dtype.kind not in 'iu' or not len(dates) or (dates<64).any() or (dates>1_000_000).any() or (dates[1:]<=dates[:-1]).any():
        raise ValueError('Invalid absolute packet targets')
    if origin.shape!=dates.shape or origin.dtype.kind not in 'iu' or not np.array_equal(origin.astype('i8'),dates.astype('i8')-2):
        raise ValueError('Forecast origins do not precede targets by two dates')
    for name in ('pred','y','sigma'):
        array=np.asarray(packet[name])
        if array.shape!=(len(dates),49) or not np.isfinite(array).all():raise ValueError('Invalid packet '+name)
    if (packet['sigma']<.0001).any() or (packet['y']<-1).any():raise ValueError('Invalid packet return/sigma domain')
    cash=np.asarray(packet.get('rf_origin'));calendar=np.asarray(packet.get('target_dates'))
    fingerprint=np.asarray(packet.get('test_features_sha'))
    if cash.shape!=dates.shape or cash.dtype.kind not in 'fiu' or not np.isfinite(cash).all() or (cash<-1).any():raise ValueError('Invalid packet origin RF')
    if calendar.shape!=dates.shape or calendar.dtype.kind!='U' or (calendar[1:]<=calendar[:-1]).any():raise ValueError('Invalid packet calendar')
    for day in calendar:
        if not re.fullmatch(r'\d{8}',str(day)):raise ValueError('Invalid packet calendar day')
        datetime.strptime(str(day),'%Y%m%d')
    if fingerprint.shape!=() or fingerprint.dtype.kind!='U' or not re.fullmatch(r'[0-9a-f]{64}',str(fingerprint)):
        raise ValueError('Invalid packet feature fingerprint')
    return packet

def _save_packet(path,packet,identity):
    path=guard_path(path);receipt=path.with_suffix('.json')
    if path.exists() or receipt.exists():raise ValueError('Partial or existing forecast is not overwritten')
    buffer=io.BytesIO();np.savez_compressed(buffer,**packet);payload=buffer.getvalue()
    temporary=path.with_name(path.name+'.tmp.'+uuid.uuid4().hex)
    with temporary.open('xb') as f:f.write(payload);f.flush();os.fsync(f.fileno())
    os.replace(temporary,path)
    atomic_json(receipt,dict(status='complete',sha256=hashlib.sha256(payload).hexdigest(),identity=identity))

def _load_packet(path,identity):
    receipt=path.with_suffix('.json')
    if not path.is_file() or not receipt.is_file():raise ValueError('Incomplete saved forecast: no automatic regeneration')
    record=json.loads(guard_path(receipt).read_text(encoding='utf8'));raw=guard_path(path).read_bytes()
    if record.get('status')!='complete' or record.get('identity')!=identity or hashlib.sha256(raw).hexdigest()!=record.get('sha256'):
        raise ValueError('Saved forecast contract/hash mismatch')
    with np.load(io.BytesIO(raw),allow_pickle=False) as saved:packet={name:saved[name].copy() for name in saved.files}
    return checked_packet(packet)

def _selection(collected,dates):
    catalog=candidates();forecasts={};truth=None;targets=None
    for candidate in catalog:
        packets=sorted(collected[candidate['id']],key=lambda p:int(p['target_indices'][0]))
        d=np.concatenate([p['target_indices'] for p in packets]);y=np.concatenate([p['y'] for p in packets])
        if targets is None:targets,truth=d,y
        elif not np.array_equal(d,targets) or not np.array_equal(y,truth):raise ValueError('Development candidate dates/truth differ')
        forecasts[candidate['id']]=np.concatenate([p['pred'] for p in packets])
    first_cal=int(np.flatnonzero(np.asarray(dates)>='20240101')[0])
    return select_candidates(catalog,targets,truth,forecasts,first_cal)

def run_predictions(dates,returns,rf,cube,first_training_target,output,contract,control):
    output=guard_path(output);forecast_dir=output/'forecasts';forecast_dir.mkdir(exist_ok=True)
    (output/'fit_receipts').mkdir(exist_ok=True)
    counters=dict(new_fits=0,reused_fits=0);collected={};selection=None;completed=0
    catalog={c['id']:c for c in candidates()}
    for template in fit_jobs():
        if control() is not True:raise RuntimeError('User control blocks next model')
        if template['phase']=='development':
            job=dict(template,candidate=catalog[template['candidate']],features='full',window=None)
        else:
            if selection is None:
                selection=_selection(collected,dates);atomic_json(output/'development_selection.json',selection)
            job=resolve_job(template,selection)
        packet_path=forecast_dir/(job['id']+'.npz')
        if list(packet_path.parent.glob(packet_path.name+'.tmp.*')):
            raise ValueError('Interrupted forecast temporary file requires review before any fit')
        material=materialize_job(job,dates,returns,cube,first_training_target)
        bound=dict(contract,job=job,train_first=material['train_first'],train_last=material['train_last'])
        identity=hashlib.sha256(canonical(bound)).hexdigest()
        feature_sha=array_digest(material['predict_X'])
        saved_packet=None
        if packet_path.exists() or packet_path.with_suffix('.json').exists():
            saved_packet=_load_packet(packet_path,identity)
            target=material['target_indices']
            expected=dict(target_indices=target,origin_indices=target-2,target_dates=np.asarray(dates)[target],
                y=np.asarray(returns)[target],sigma=material['sigma'],rf_origin=np.asarray(rf)[target-2])
            if str(saved_packet['test_features_sha'])!=feature_sha or any(not np.array_equal(saved_packet[k],v) for k,v in expected.items()):
                raise ValueError('Saved forecast differs from current features/dates/truth/sigma/RF')
            model_folder=guard_path(output/'models'/checkpoint_key(bound,job['candidate'],job['seed'],material['X'],material['y']))
            if not (model_folder/'receipt.json').is_file() or not (model_folder/'model.joblib').is_file():
                raise ValueError('Completed forecast has no matching model checkpoint; no automatic refit')
        start=time.perf_counter()
        atomic_json(output/'progress.json',dict(status='fitting_or_restoring',expected=514,completed_fits=completed,
            **counters,current_job=job['id'],family=job['family'],pid=os.getpid(),research_complete=False))
        with (output/'fit_events.jsonl').open('a',encoding='utf8') as f:
            f.write(json.dumps(dict(event='started',job=job['id'],pid=os.getpid(),unix=time.time()))+'\n');f.flush();os.fsync(f.fileno())
        model,warning_records=fit_checkpointed(output/'models',bound,job['candidate'],job['seed'],
            material['X'],material['y'],counters,control)
        if saved_packet is not None:
            packet=saved_packet
        else:
            if control() is not True:raise RuntimeError('User control blocks prediction')
            target=material['target_indices']
            pred=np.asarray(model.predict(material['predict_X']),dtype=float).reshape(len(target),49)
            packet=checked_packet(dict(target_indices=target,origin_indices=target-2,
                target_dates=np.asarray(dates)[target],pred=pred,y=np.asarray(returns)[target],sigma=material['sigma'],
                rf_origin=np.asarray(rf)[target-2],test_features_sha=np.array(feature_sha)))
            if control() is not True:raise RuntimeError('User control blocks forecast publication')
            _save_packet(packet_path,packet,identity)
        if control() is not True:raise RuntimeError('User control blocks fit completion publication')
        collected.setdefault(job['series'],[]).append(packet)
        completed+=1
        record=dict(job=job['id'],family=job['family'],phase=job['phase'],elapsed_seconds=time.perf_counter()-start,
            warnings=warning_records,train_first=material['train_first'],train_last=material['train_last'],
            forecast=str(packet_path),contract_sha256=identity,**counters)
        atomic_json(output/'fit_receipts'/ (job['id']+'.json'),record)
        with (output/'fit_events.jsonl').open('a',encoding='utf8') as f:
            f.write(json.dumps(dict(event='completed',**record),ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
        del model,material
    if completed!=514 or sum(counters.values())!=514:raise ValueError('Actual fit accounting differs from frozen budget')
    if control() is not True:raise RuntimeError('User control blocks final fit completion')
    atomic_json(output/'progress.json',dict(status='fits_complete_evaluation_pending',expected=514,
        completed_fits=completed,**counters,pid=os.getpid(),research_complete=False))
    if control() is not True:raise RuntimeError('User control blocks evaluation handoff')
    return collected,selection,counters
