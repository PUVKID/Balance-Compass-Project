"""One explicitly gated run. No schedule, retry loop, installation, or14 retraining."""
import argparse,json,os,sys,hashlib,shutil,uuid,traceback,faulthandler,io
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DATA='data/normalized/industry49_vw_daily_1989_2025.npz'
DATA_SHA='4c6948e42b75e76416d461aeed962bf4ff6ad502be024c44ee8628d054e63a04'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--gate',type=Path,required=True)
    parser.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    gate=json.loads(args.gate.read_text(encoding='utf-8-sig'))
    gate_sha=hashlib.sha256(json.dumps(gate,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')).hexdigest()
    from financelab.execution_gate import validate_gate,read_control,assert_resume_identity
    buffers={DATA:None}
    validate_gate(gate,ROOT,buffers)
    required={p.relative_to(ROOT).as_posix() for p in (ROOT/'financelab').glob('*.py')}
    required.update({'run_finance.py',DATA,'docs/15차_금융프로토콜_확정안_1.md'})
    if not required.issubset(gate['files']) or gate['files'][DATA]!=DATA_SHA:
        raise ValueError('required source/data manifest is incomplete')
    if gate.get('independent_code_review_passed') is not True or gate.get('independent_method_review_passed') is not True:
        raise ValueError('independent pre-execution reviews required')
    if gate.get('python_executable')!=sys.executable or gate.get('python_executable_sha256')!=hashlib.sha256(Path(sys.executable).read_bytes()).hexdigest():
        raise ValueError('runtime identity mismatch')
    receipt=ROOT.parent/'14차'/'논문_비공개'/'14차_논문완료_영수증.json'
    paper=json.loads(receipt.read_text(encoding='utf-8-sig'))
    if paper.get('status')!='PRIVATE_TEN_PAGE_MANUSCRIPT_COMPLETED_WITH_SCOPED_VALIDATION':raise ValueError('14paper completion prerequisite')
    output=Path(gate['output']).resolve();allowed=(ROOT.parents[1]/'실제 실험'/'15차').resolve()
    if not output.is_relative_to(allowed) or output==allowed:raise ValueError('invalid15output directory')
    if shutil.disk_usage(ROOT).free<20*1024**3:raise ValueError('20GiB free disk gate')
    if output.exists() and not args.resume:raise FileExistsError('use explicit reviewed resume; no automatic restart')
    if args.resume and not output.is_dir():raise ValueError('resume output does not exist')
    output.mkdir(parents=True,exist_ok=True)
    # Environment limits are applied before NumPy/sklearn import; no RAM wait.
    for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):os.environ[name]='2'
    from financelab.engine import write_json,run_predictions,build_feature_bank,publish_pending_results
    from financelab.checkpoint import guard_path
    guard_path(output)
    lock=output/'run.lock';token=uuid.uuid4().hex
    with lock.open('x',encoding='utf8') as f:json.dump({'pid':os.getpid(),'token':token},f)
    control=output/'control.json'
    try:
        if args.resume:
            previous=json.loads((output/'run_identity.json').read_text(encoding='utf8'))
            assert_resume_identity(previous,gate['run_id'],gate_sha)
        else:
            write_json(output/'run_identity.json',{'run_id':gate['run_id'],'gate_files':gate['files'],'approved_gate_sha256':gate_sha,'python':sys.executable})
            if control.exists():raise ValueError('existing user control must not be overwritten')
            write_json(control,{'status':'running','targets':[],'intent':None})
        if not read_control(control):raise ValueError('user pause/stop blocks run; no automatic resume')
        with (output/'fatal_native.log').open('a',encoding='utf8') as fatal:
            faulthandler.enable(file=fatal,all_threads=True)
            import numpy as np,sklearn,scipy,joblib
            versions={'numpy':np.__version__,'sklearn':sklearn.__version__,'scipy':scipy.__version__,'joblib':joblib.__version__}
            if gate.get('package_versions')!=versions:raise ValueError('package version mismatch')
            # Consume the very bytes verified above, not a second mutable read.
            with np.load(io.BytesIO(buffers[DATA]),allow_pickle=False) as source:
                dates=source['dates'].copy();returns=source['returns'].copy();rf=source['rf'].copy();assets=source['assets'].copy()
            if returns.shape!=(9319,49) or dates.shape!=(9319,) or rf.shape!=(9319,) or len(assets)!=49:
                raise ValueError('normalized panel dimensions')
            if dates[0]!='19890103' or dates[-1]!='20251231' or (dates[1:]<=dates[:-1]).any() or not np.isfinite(returns).all() or not np.isfinite(rf).all() or (returns < -1).any():raise ValueError('normalized panel domain')
            contract={'run_id':gate['run_id'],'frozen_files':gate['files'],'runtime':versions,'python_sha':gate['python_executable_sha256']}
            collected,chosen,primary=run_predictions(dates,returns,rf,output,contract,lambda:read_control(control))
            if not read_control(control):raise ValueError('control blocks evaluation')
            bank=build_feature_bank(returns,rf,lambda:read_control(control))
            from financelab.result_paths import evaluate_family
            from financelab.evaluation_store import load_completed,save_completed
            summary={'status':'outputs_ready_for_independent_validation','research_complete':False,'primary_family':primary,'models':{}}
            for family,candidate in chosen.items():
                if not read_control(control):raise ValueError('control blocks next evaluation family')
                evaluation_contract={**contract,'family':family,'candidate':candidate,'primary':family==primary}
                restored=load_completed(output,family,evaluation_contract)
                if restored is not None:
                    summary['models'][family]=restored
                    continue
                cal=collected[('calibration',candidate)];test=collected[('test',candidate)]
                ct,cp=np.concatenate(cal[0]),np.concatenate(cal[1]);tt,tp=np.concatenate(test[0]),np.concatenate(test[1])
                interval,simulations,inference=evaluate_family(ct,cp,tt,tp,bank,returns,rf,lambda:read_control(control),family==primary)
                arrays={'target_indices':tt,'target_dates':dates[tt],'truth':returns[tt],'prediction':tp,
                    'low':interval['low'],'high':interval['high'],'q':interval['q'],'coverage_by_date':interval['coverage_by_date']}
                strategy_summary={}
                for cost,modes in simulations.items():
                    strategy_summary[cost]={}
                    for mode,result in modes.items():
                        arrays[f'{cost}_{mode}_net_returns']=result['net_returns'];arrays[f'{cost}_{mode}_wealth']=result['wealth'];arrays[f'{cost}_{mode}_fees']=result['fees']
                        strategy_summary[cost][mode]={'terminal_wealth':float(result['wealth'][-1]),'mean_net_return':float(result['net_returns'].mean()),'fee_total':float(result['fees'].sum())}
                model_summary={'candidate':candidate,'prediction_metrics':{k:v for k,v in interval.items() if isinstance(v,float)},'strategies':strategy_summary,
                    'inference':inference if family==primary else {'status':'secondary_model_no_confirmatory_claim'}}
                # Preserve a completed calculation atomically, then honor a newly
                # arrived stop before subsequent stages or a completion claim.
                save_completed(output,family,evaluation_contract,arrays,model_summary)
                summary['models'][family]=model_summary
            publish_pending_results(output,summary,lambda:read_control(control))
    except BaseException as error:
        failure_name='failure_'+token+'.json'
        write_json(output/failure_name,{'status':'failed_or_control_blocked','attempt_token':token,'approved_gate_sha256':gate_sha,'type':type(error).__name__,'message':str(error),'traceback':traceback.format_exc(),'automatic_retry':False})
        write_json(output/'latest_failure_pointer.json',{'file':failure_name,'status':'failed_or_control_blocked'})
        raise
    finally:
        try:
            if json.loads(lock.read_text(encoding='utf8')).get('token')==token:lock.unlink()
        except (OSError,ValueError):pass

if __name__=='__main__':main()
