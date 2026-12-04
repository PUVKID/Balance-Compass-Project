"""Expanding quarterly prediction engine; execution authorization is external."""
from pathlib import Path
import json,os,math
import numpy as np
from .features import features_at,training_targets
from .protocol import CANDIDATES,quarter_plan,selection_mask,model_factory

def quarter_indices(dates,year,quarter):
    d=np.asarray(dates)
    return np.flatnonzero((d>=f'{year}{3*quarter-2:02d}01')&(d<=f'{year}{3*quarter:02d}31'))

def build_feature_bank(returns,rf,control=None):
    if len(returns)<65:raise ValueError('insufficient feature history')
    result=[]
    for target in range(64,len(returns)):
        if control is not None and control() is not True:raise RuntimeError('preparation paused/stopped')
        result.append(features_at(returns,rf,target-2))
    return np.stack(result)

def validation_choice(rows,returns,first_calibration_target):
    scores={}
    for candidate,(targets,predictions) in rows.items():
        targets=np.asarray(targets);predictions=np.asarray(predictions)
        if targets.ndim!=1 or predictions.shape!=(len(targets),returns.shape[1]) or not np.isfinite(predictions).all():
            raise ValueError('invalid validation predictions')
        eligible=selection_mask(targets,first_calibration_target)
        if not eligible.any():raise ValueError('no matured validation labels')
        scores[candidate]=float(np.abs(predictions[eligible]-returns[targets[eligible]]).mean())
    if set(scores)!=set(CANDIDATES):raise ValueError('exact five candidates required')
    chosen={family:min((c for c in scores if CANDIDATES[c]['family']==family),key=lambda c:(scores[c],c)) for family in ('ridge','hgb')}
    primary=CANDIDATES[min(chosen.values(),key=lambda c:(scores[c],c))]['family']
    return chosen,primary,scores

def write_json(path,value):
    path=Path(path);temporary=path.with_name(path.name+'.writing')
    with temporary.open('x',encoding='utf8') as f:
        json.dump(value,f,ensure_ascii=False,allow_nan=False,sort_keys=True,indent=2);f.flush();os.fsync(f.fileno())
    os.replace(temporary,path)

def publish_pending_results(output,summary,control):
    if control() is not True:raise ValueError('control blocks final result publication')
    write_json(Path(output)/'summary.json',summary)
    if control() is not True:raise ValueError('control blocks final progress publication')
    write_json(Path(output)/'progress.json',{'status':'outputs_ready_for_independent_validation','completed_fits':188,'expected_fits':188,'research_complete':False})

def run_predictions(dates,returns,rf,out,contract,control):
    """Called only after runner verifies immutable gate. No automatic retry."""
    from .checkpoint import fit_or_restore,digest
    from threadpoolctl import threadpool_limits
    out=Path(out);bank=build_feature_bank(returns,rf,control)
    start=int(np.flatnonzero(dates>='19900101')[0]);firstcal=int(np.flatnonzero(dates>='20150101')[0])
    counters={'new_fits':0,'reused_fits':0};collected={};chosen=None;primary=None
    for item in quarter_plan():
        targets=quarter_indices(dates,item['year'],item['quarter'])
        if not len(targets):raise ValueError('missing planned quarter')
        stage=item['stage']
        if stage!='validation' and chosen is None:
            val={c:(np.concatenate(collected[('validation',c)][0]),np.concatenate(collected[('validation',c)][1])) for c in CANDIDATES}
            chosen,primary,scores=validation_choice(val,returns,firstcal)
            write_json(out/'selection.json',{'chosen':chosen,'primary_family':primary,'mae':scores,'selection_asof_target_index':firstcal-2})
        candidates=item['candidates'] if stage=='validation' else [chosen['ridge'],chosen['hgb']]
        train=training_targets(int(targets[0]),start)
        X=bank[train-64].reshape(-1,bank.shape[-1]);y=returns[train].reshape(-1)
        testX=bank[targets-64].reshape(-1,bank.shape[-1])
        for candidate in candidates:
            if control() is not True:raise RuntimeError('user control blocks next model')
            fitcontract={**contract,'stage':stage,'year':item['year'],'quarter':item['quarter'],'candidate':candidate,
                'train_first_target':int(train[0]),'train_last_target':int(train[-1]),'first_prediction_target':int(targets[0]),'parameters':CANDIDATES[candidate]}
            key=f'{stage}_{item["year"]}q{item["quarter"]}_{candidate}'
            with threadpool_limits(limits=2):
                model=fit_or_restore(out/'checkpoints',fitcontract,lambda:model_factory(candidate),X,y,counters,control)
                prediction=model.predict(testX).reshape(len(targets),returns.shape[1])
            if not np.isfinite(prediction).all():raise ValueError('nonfinite prediction')
            path=out/(key+'.npz')
            receipt=out/(key+'_receipt.json')
            if path.exists():
                if not receipt.is_file():raise ValueError('prediction receipt missing; no overwrite')
                record=json.loads(receipt.read_text(encoding='utf8'))
                if record.get('sha256')!=digest(path) or record.get('contract')!=fitcontract:
                    raise ValueError('existing prediction integrity mismatch')
                with np.load(path,allow_pickle=False) as saved:
                    if not np.array_equal(saved['targets'],targets) or not np.array_equal(saved['predictions'],prediction):
                        raise ValueError('restored prediction differs; preserve original')
            else:
                if receipt.exists():raise ValueError('orphan prediction receipt; no overwrite')
                with path.open('xb') as f:
                    np.savez_compressed(f,targets=targets,predictions=prediction);f.flush();os.fsync(f.fileno())
                write_json(receipt,{'artifact':path.name,'sha256':digest(path),'contract':fitcontract,'counts':dict(counters)})
            groups=collected.setdefault((stage,candidate),([],[]));groups[0].append(targets.copy());groups[1].append(prediction)
            write_json(out/'progress.json',{'status':'running','stage':stage,'last_model':key,'expected_fits':188,**counters})
    if counters['new_fits']+counters['reused_fits']!=188:raise ValueError('fit budget count mismatch')
    # Stage receipts remain even if later numerical evaluation fails.
    write_json(out/'predictions_complete.json',{'status':'predictions_ready_for_validation','expected_fits':188,**counters,'chosen':chosen,'primary_family':primary})
    return collected,chosen,primary
