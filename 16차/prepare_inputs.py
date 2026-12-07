"""One-shot cached-source extension. Requires a separately reviewed execution freeze."""
from pathlib import Path
import argparse,hashlib,io,json,os,sys,importlib.metadata
import numpy as np
from bandlab.inputs import checked_member,parse_extension
from baseline15.checkpoint import guard_path

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'15차'
INPUTS={
 'industry':dict(path=OLD/'data/raw/49_Industry_Portfolios_daily_CSV.zip',
    sha='b9d36d571e968d71f7b03207e7fed6398554f953719b8c1bf3ee3ad8d00e7520',
    member='49_Industry_Portfolios_Daily.csv',marker='Average Value Weighted Returns -- Daily',columns=49),
 'rf':dict(path=OLD/'data/raw/F-F_Research_Data_Factors_daily_CSV.zip',
    sha='96c23b88e651cbfff3740a53f8225e59ee39893371e96385a1d8125ec2cd9c89',
    member='F-F_Research_Data_Factors_daily.csv',marker=None,columns=4)}
PREFIX_SHA='4c6948e42b75e76416d461aeed962bf4ff6ad502be024c44ee8628d054e63a04'

def sha(data):return hashlib.sha256(data).hexdigest()

def runtime_fingerprint():
    return dict(python=sys.version,executable=sys.executable,executable_sha=sha(Path(sys.executable).read_bytes()),
        base_executable_sha=sha(Path(sys._base_executable).read_bytes()),
        packages={key:importlib.metadata.version(package) for key,package in
            [('numpy','numpy'),('sklearn','scikit-learn'),('scipy','scipy'),('joblib','joblib')]})

def check_freeze(path):
    path=guard_path(path);freeze_bytes=path.read_bytes();freeze=json.loads(freeze_bytes.decode('utf-8-sig'))
    if freeze.get('status')!='READY_FOR_SINGLE_ACTUAL_RUN' or freeze.get('fit_budget')!=514:
        raise ValueError('Independent execution freeze required before real extension')
    if freeze.get('prior_evaluation_exposure')!='prior_parser_exposure_possible_not_used_in_fit_or_selection':
        raise ValueError('Evaluation exposure disclosure is required')
    for item in freeze.get('source_files',[]):
        file=guard_path(ROOT/item['relative_path'],ROOT)
        if sha(file.read_bytes())!=item['sha256']:raise ValueError('Frozen code bytes changed')
    bound={x['relative_path'] for x in freeze.get('source_files',[])}
    required={p.relative_to(ROOT).as_posix() for folder in ('bandlab','baseline15') for p in (ROOT/folder).glob('*.py')}
    required.update({'prepare_inputs.py','bandlab/inputs.py','bandlab/plan.py','bandlab/all_results.py','bandlab/engine.py',
        'run_comprehensive.py','docs/16차_종합연구_설계.md','docs/16차_기계판독_비교원장_초안.json'})
    if len(bound)!=len(freeze.get('source_files',[])) or not required<=bound:
        raise ValueError('Missing required frozen entry points')
    if freeze.get('independent_code_gate') is not True or freeze.get('user_stop_gate_preserved') is not True:
        raise ValueError('Missing independent code/control gate')
    if freeze.get('independent_method_gate') is not True or freeze.get('comparison_rows')!=5670 or freeze.get('runtime')!=runtime_fingerprint():
        raise ValueError('Incomplete method/matrix/runtime execution gate')
    gate_path=guard_path(ROOT/freeze.get('independent_gate_report',''),ROOT)
    if not gate_path.is_file():raise ValueError('Missing independent execution gate report')
    gate_bytes=gate_path.read_bytes()
    if sha(gate_bytes)!=freeze.get('independent_gate_report_sha256'):raise ValueError('Independent gate report SHA mismatch')
    report=json.loads(gate_bytes.decode('utf-8-sig'))
    source_manifest_sha=sha(json.dumps(freeze['source_files'],ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf8'))
    if report.get('status')!='PASS_EXECUTION_CONTRACT_ONLY' or report.get('reviewed_source_manifest_sha256')!=source_manifest_sha or report.get('reviewed_runtime')!=freeze['runtime']:
        raise ValueError('Independent gate is not bound to current code/runtime')
    return freeze,sha(freeze_bytes)

def prepare(freeze_path,control=None,owner_token=None):
    freeze,freeze_sha=check_freeze(freeze_path)
    from bandlab.engine import read_control
    if '..' in Path(freeze['output']).parts:raise ValueError('Parent traversal in approved output refused')
    approved_output=guard_path(Path(freeze['output']))
    allowed=(ROOT.parents[1]/'실제 실험/16차').absolute()
    if not approved_output.is_relative_to(allowed) or approved_output==allowed:raise ValueError('Invalid approved output')
    owner=json.loads(guard_path(allowed/'owner.lock').read_text(encoding='utf8'))
    if owner_token is None or owner.get('token')!=owner_token or owner.get('pid')!=os.getpid() or Path(owner.get('output','')).absolute()!=approved_output:
        raise ValueError('Input preparation requires the official runner owner lock')
    def permitted():return read_control(approved_output/'control.json') and (control is None or control() is True)
    if not permitted():raise RuntimeError('User control blocks input preparation')
    dest=guard_path(ROOT/'data/normalized');output=dest/'industry49_vw_daily_1989_2026Q3.npz'
    receipt=guard_path(ROOT/'docs/16차_자료확장_영수증.json')
    if output.exists() or receipt.exists():raise ValueError('Extension already exists: no automatic repeat')
    prefix_path=guard_path(OLD/'data/normalized/industry49_vw_daily_1989_2025.npz')
    prefix=prefix_path.read_bytes()
    if sha(prefix)!=PREFIX_SHA:raise ValueError('Old normalized prefix SHA mismatch')
    with np.load(io.BytesIO(prefix),allow_pickle=False) as data:
        if set(data.files)!={'dates','assets','returns','rf'}:raise ValueError('Prefix schema changed')
        dates=data['dates'].copy();assets=data['assets'].copy();returns=data['returns'].copy();rf=data['rf'].copy()
    if dates.dtype.kind!='U' or dates[-1]>'20251231' or returns.shape!=(len(dates),49) or rf.shape!=(len(dates),):
        raise ValueError('Unexpected normalized prefix')
    parsed={};read_receipts=[]
    for role,item in INPUTS.items():
        if not permitted():raise RuntimeError('User control blocks next cached source')
        raw=guard_path(item['path']).read_bytes()
        text=checked_member(raw,item['sha'],item['member'])
        parsed[role]=parse_extension(text,item['marker'],item['columns'])
        read_receipts.append(dict(role=role,path=str(item['path']),sha256=item['sha'],bytes=len(raw),buffer_reads=1))
    newdates,names,newreturns=parsed['industry'];rfdates,rfnames,rfvalues=parsed['rf']
    if names!=assets.tolist() or rfnames!=['Mkt-RF','SMB','HML','RF'] or rfdates!=newdates:
        raise ValueError('Industry/RF name or date alignment mismatch')
    if newdates[-1]!='20260930':raise ValueError('Declared extension end is absent')
    appended_r=np.asarray(newreturns,dtype=returns.dtype);appended_rf=np.asarray(rfvalues,dtype=rf.dtype)[:,3]
    combined=dict(dates=np.concatenate([dates,np.asarray(newdates,dtype=dates.dtype)]),assets=assets,
        returns=np.concatenate([returns,appended_r]),rf=np.concatenate([rf,appended_rf]))
    if not np.isfinite(combined['returns']).all() or not np.isfinite(combined['rf']).all() or (np.diff(combined['dates'].astype('i8'))<=0).any():
        raise ValueError('Invalid combined normalized panel')
    if combined['returns'][:len(dates)].tobytes()!=returns.tobytes() or combined['rf'][:len(dates)].tobytes()!=rf.tobytes():
        raise ValueError('Historical numeric prefix changed')
    if not permitted():raise RuntimeError('User control blocks normalized publication')
    dest.mkdir(parents=True,exist_ok=True);guard_path(dest)
    buffer=io.BytesIO();np.savez_compressed(buffer,**combined);output_bytes=buffer.getvalue()
    with output.open('xb') as file:file.write(output_bytes);file.flush();os.fsync(file.fileno())
    if not permitted():raise RuntimeError('User control blocks normalization receipt')
    record=dict(status='STRUCTURAL_EXTENSION_ONLY_NOT_SCIENTIFIC_SUCCESS',output=str(output),
        output_sha256=sha(output_bytes),prefix_sha256=PREFIX_SHA,prefix_arrays_byte_preserved=True,
        source_reads=read_receipts,extension_dates=len(newdates),extension_first=newdates[0],extension_last=newdates[-1],
        source_vintage='202609',pit_certified=False,tradable_instruments=False,redistribution_authorized=False,
        research_fits=0,automatic_retries=0,pid=os.getpid(),python=sys.executable,
        freeze_sha256=freeze_sha)
    with receipt.open('x',encoding='utf8') as file:json.dump(record,file,ensure_ascii=False,indent=2);file.flush();os.fsync(file.fileno())
    return record

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--freeze',required=True);args=parser.parse_args()
    print(json.dumps(prepare(args.freeze),ensure_ascii=False))
