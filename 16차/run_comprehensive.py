"""Single frozen comprehensive run. No schedule, package changes, or automatic retry."""
import argparse,faulthandler,hashlib,io,json,os,shutil,sys,time,traceback,uuid
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[1]
THREAD_ENV=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')

def digest(data):return hashlib.sha256(data).hexdigest()

def _run(args,token,state):
    faulthandler.enable(all_threads=True)
    for name in THREAD_ENV:os.environ[name]='2'
    provisional_bytes=args.freeze.read_bytes();provisional=json.loads(provisional_bytes.decode('utf-8-sig'))
    output=Path(provisional['output']).absolute();allowed=(PROJECT/'실제 실험/16차').absolute()
    if '..' in output.parts or '..' in allowed.parts:raise ValueError('Parent traversal in output path refused')
    if not output.is_relative_to(allowed) or output==allowed:raise ValueError('Output must be a new round16 experiment directory')
    for p in (output,*output.parents):
        if p.is_symlink() or (p.exists() and p.is_junction()):raise ValueError('Reparse output path refused')
    resume=args.resume_authorization is not None
    if output.exists() and not resume:raise ValueError('Existing experiment is never automatically restarted')
    if resume and not output.is_dir():raise ValueError('Explicit resume requires existing experiment')
    if shutil.disk_usage(ROOT).free<20*1024**3:raise ValueError('20GiB free disk required')
    allowed.mkdir(parents=True,exist_ok=True)
    lock=allowed/'owner.lock'
    with lock.open('x',encoding='utf8') as f:
        json.dump(dict(pid=os.getpid(),token=token,created_unix=time.time(),output=str(output)),f);f.flush();os.fsync(f.fileno())
    state['lock']=lock
    output.mkdir(parents=True,exist_ok=resume)
    state['output']=output
    try:
        with (output/'fatal_native.log').open('a',encoding='utf8') as fatal:
            faulthandler.enable(file=fatal,all_threads=True)
            import numpy as np,sklearn,scipy,joblib
            from prepare_inputs import check_freeze,prepare
            from bandlab.engine import atomic_json,read_control,validate_resume,run_predictions
            from bandlab.workflow import build_feature_cube
            from baseline15.checkpoint import guard_path
            freeze,freeze_sha=check_freeze(args.freeze)
            if freeze_sha!=digest(provisional_bytes):raise ValueError('Freeze changed during startup')
            required={p.relative_to(ROOT).as_posix() for folder in ('bandlab','baseline15') for p in (ROOT/folder).glob('*.py')}
            required.update({'prepare_inputs.py','run_comprehensive.py','docs/16차_종합연구_설계.md','docs/16차_기계판독_비교원장_초안.json'})
            if not required<={x['relative_path'] for x in freeze['source_files']}:raise ValueError('Incomplete scientific source freeze')
            versions=dict(numpy=np.__version__,sklearn=sklearn.__version__,scipy=scipy.__version__,joblib=joblib.__version__)
            actual_runtime=dict(python=sys.version,executable=sys.executable,executable_sha=digest(Path(sys.executable).read_bytes()),
                base_executable_sha=digest(Path(sys._base_executable).read_bytes()),packages=versions)
            if freeze.get('runtime')!=actual_runtime:raise ValueError('Unapproved runtime fingerprint')
            if freeze.get('independent_method_gate') is not True or freeze.get('comparison_rows')!=5670:
                raise ValueError('Independent method and full matrix gates required')
            identity=dict(run_id=freeze['run_id'],freeze_sha=freeze_sha,runtime=actual_runtime)
            control=output/'control.json'
            if resume:
                authorization=json.loads(guard_path(args.resume_authorization).read_text(encoding='utf-8-sig'))
                if authorization.get('status')!='EXPLICIT_REVIEWED_RESUME' or authorization.get('run_id')!=freeze['run_id'] or authorization.get('freeze_sha')!=freeze_sha or authorization.get('failure_reviewed') is not True:
                    raise ValueError('Explicit failure review and same-contract resume authorization required')
                validate_resume(json.loads((output/'run_identity.json').read_text(encoding='utf8')),identity)
            else:
                if control.exists():raise ValueError('Existing user control is never overwritten')
                atomic_json(control,dict(status='running',targets=[],intent=None))
                atomic_json(output/'run_identity.json',identity)
            def permitted():
                return read_control(control) and shutil.disk_usage(ROOT).free>=20*1024**3
            if not permitted():raise RuntimeError('User control/disk blocks input extension')
            receipt_path=ROOT/'docs/16차_자료확장_영수증.json'
            if not receipt_path.exists():prepare(args.freeze,control=permitted,owner_token=token)
            if not permitted():raise RuntimeError('User control/disk blocks prepared input consumption')
            receipt=json.loads(receipt_path.read_text(encoding='utf8'))
            if receipt.get('freeze_sha256')!=freeze_sha:raise ValueError('Prepared input belongs to another frozen contract')
            data_path=guard_path(receipt['output'],ROOT)
            if not permitted():raise RuntimeError('User control/disk blocks normalized bytes read')
            data_bytes=data_path.read_bytes()
            if digest(data_bytes)!=receipt['output_sha256']:raise ValueError('Normalized input SHA mismatch')
            with np.load(io.BytesIO(data_bytes),allow_pickle=False) as data:
                if set(data.files)!={'dates','assets','returns','rf'}:raise ValueError('Unexpected normalized schema')
                dates,assets,returns,rf=(data[k].copy() for k in ('dates','assets','returns','rf'))
            del data_bytes
            if returns.shape!=(len(dates),49) or rf.shape!=(len(dates),) or assets.shape!=(49,) or dates[0]!='19890103' or dates[-1]!='20260930' or (dates[1:]<=dates[:-1]).any() or not np.isfinite(returns).all() or not np.isfinite(rf).all() or (returns<-1).any() or (rf<-1).any():
                raise ValueError('Normalized panel shape/domain mismatch')
            first_training=int(np.flatnonzero(dates>='19900101')[0])
            atomic_json(output/'progress.json',dict(status='feature_preparation',completed_fits=0,expected=514,new_fits=0,reused_fits=0,pid=os.getpid(),research_complete=False))
            cube=build_feature_cube(returns,rf,first_training,permitted)
            contract=dict(identity,data_sha256=receipt['output_sha256'],source_files=freeze['source_files'])
            collected,selection,counters=run_predictions(dates,returns,rf,cube,first_training,output,contract,permitted)
            if not permitted():raise RuntimeError('User control/disk blocks result evaluation')
            from bandlab.all_results import evaluate_all
            summary=evaluate_all(collected,selection,dates,returns,rf,output,permitted,assets=assets)
            if not permitted():raise RuntimeError('User control/disk blocks final result publication')
            summary.update(status='OUTPUTS_READY_FOR_INDEPENDENT_VALIDATION',research_complete=False,
                run_id=freeze['run_id'],actual_fits=514,**counters)
            atomic_json(output/'summary.json',summary)
            if not permitted():raise RuntimeError('User control/disk blocks final progress publication')
            atomic_json(output/'progress.json',dict(status='outputs_ready_for_independent_validation',completed_fits=514,
                expected=514,**counters,pid=os.getpid(),research_complete=False))
            if not permitted():raise RuntimeError('User control/disk blocks final handoff')
    except BaseException as error:
        failure=dict(status='FAILED_OR_USER_CONTROL_BLOCKED',type=type(error).__name__,message=str(error),
            traceback=traceback.format_exc(),automatic_retry=False,pid=os.getpid(),unix=time.time())
        # Standard-library fallback also preserves failures before numerical imports finish.
        name=output/('failure_'+token+'.json')
        with name.open('x',encoding='utf8') as f:json.dump(failure,f,ensure_ascii=False,indent=2);f.flush();os.fsync(f.fileno())
        raise
    finally:
        try:
            if json.loads(lock.read_text(encoding='utf8')).get('token')==token:lock.unlink()
        except (OSError,ValueError):pass

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--freeze',type=Path,required=True)
    parser.add_argument('--resume-authorization',type=Path)
    args=parser.parse_args();token=uuid.uuid4().hex;state={}
    try:
        _run(args,token,state)
    except BaseException as error:
        folder=state.get('output',ROOT/'docs')
        name=folder/('failure_'+token+'.json')
        try:
            if not name.exists():
                with name.open('x',encoding='utf8') as f:
                    json.dump(dict(status='STARTUP_OR_RUN_FAILED',type=type(error).__name__,message=str(error),
                        traceback=traceback.format_exc(),pid=os.getpid(),automatic_retry=False),f,ensure_ascii=False,indent=2)
                    f.flush();os.fsync(f.fileno())
        except OSError as record_error:
            print('Failure record unavailable: '+str(record_error),file=sys.stderr)
        raise
    finally:
        lock=state.get('lock')
        if lock is not None:
            try:
                if json.loads(lock.read_text(encoding='utf8')).get('token')==token:lock.unlink()
            except (OSError,ValueError):pass

if __name__=='__main__':main()
