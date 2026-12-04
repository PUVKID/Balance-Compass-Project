"""Sequential v14 supervisor. Execution requires an externally hashed final freeze."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import sys
import sysconfig
import uuid
from importlib import metadata
from .frozen_execution import load_frozen_plan, check_resources, file_sha256, require
from .execution_environment import resource_snapshot
from .runtime import RunLock, atomic_json, now, save_owned_state, read_state_json
from .owned_child import run_owned_child

STEPS=(
    {'name':'primary_general','fits':8,'output':'주분석/결과','holdout':None},
    {'name':'primary_seoul','fits':8,'output':'주분석/홀드아웃결과','holdout':'서울특별시'},
    {'name':'primary_combined','fits':0,'output':'주분석/가설통합결과','holdout':'서울특별시'},
    {'name':'exploratory_general','fits':8,'output':'탐색/전국','holdout':None},
    {'name':'exploratory_seoul','fits':8,'output':'탐색/서울','holdout':'서울특별시'},
)

def runtime_fingerprint():
    return dict(python=sys.version,executable_sha256=file_sha256(sys._base_executable),
        packages={name:metadata.version(name) for name in
            ('numpy','pandas','scikit-learn','scipy','threadpoolctl','matplotlib','joblib')},
        scope='versions_and_base_executable_bytes_not_all_installed_package_bytes')

def _check_runtime(plan):
    actual=runtime_fingerprint()
    require(plan.get('runtime_fingerprint')==actual,'frozen runtime fingerprint missing/changed')
    return actual

def _dashboard_path(root):
    return Path(root)/'공개 검토 기록/새 연구 14차/실행진행.json'

def _read_state(path):
    state=read_state_json(path)
    require(isinstance(state,dict),'execution state must be a JSON object')
    return state

def _save_progress(path,state):
    if Path(path).exists():_read_state(path)
    return save_owned_state(path,state)

def _mirror_progress(root,state):
    keys=('run_id','status','stage','started_at','finished_at','updated_at',
          'expected_model_fits','completed_model_fits','progress_unit')
    public={key:state[key] for key in keys if key in state}
    return _save_progress(_dashboard_path(root),public)

def _check_resources(root,plan):
    observed=resource_snapshot(root)
    check_resources(plan['resource_policy'],available_memory_bytes=observed['available_memory_bytes'],
                    free_disk_bytes=observed['free_disk_bytes'])
    return observed

def _verify_outputs(root,plan,output):
    from .result_rows import compare_prediction_rows
    summaries={};paths=[]
    for step in STEPS:
        path=output/step['output']/'summary.json';paths.append(path)
    for target in ('jeonse','monthly'):
        paths.extend([output/'주분석/결과'/f'{target}_predictions.csv',
            output/'주분석/홀드아웃결과'/f'{target}_predictions.csv',
            output/'탐색/전국'/f'{target}_expansion_predictions.csv',
            output/'탐색/서울'/f'{target}_expansion_predictions.csv'])
    before={str(path.relative_to(output)):file_sha256(path) for path in paths}
    for step in STEPS:
        path=output/step['output']/'summary.json'
        summaries[step['name']]=json.loads(path.read_text(encoding='utf-8-sig'))
    contract=(root/plan['references']['contract_manifest']['path']).resolve()
    sources=summaries['primary_general'].get('provenance',{}).get('sources')
    require(bool(sources),'source provenance missing')
    for name,summary in summaries.items():
        require(summary.get('mode')=='REAL','non-real saved result')
        provenance=summary.get('provenance',{})
        require(provenance.get('manifest')==str(contract) and provenance.get('sources')==sources,
                'saved result input provenance differs')
        if name.startswith('exploratory'):
            require(summary.get('evaluation_mode')=='retrospective_snapshot' and
                    summary.get('inference_role')=='exploratory','exploratory role/mode changed')
            feature=json.loads((root/plan['references']['feature_manifest']['path']).read_text(encoding='utf-8-sig'))
            require(summary.get('feature_sha256')==feature['sha256'],'saved feature digest differs')
            require(summary.get('join_audit',{}).get('features',{}).get('regional_store_count',{}).get('matched_rows')==2827395,
                    'saved matched count changed')
            require(summary['join_audit']['features']['regional_store_count'].get('unmatched_rows')==30054,
                    'saved missing count changed')
        elif name!='primary_combined':
            expected=None if name=='primary_general' else '서울특별시'
            require(summary.get('holdout_region')==expected,'saved primary holdout changed')
    rows={}
    for target,count,unknown in (('jeonse',372671,3),('monthly',377571,1)):
        rows[target]=compare_prediction_rows(output/'주분석/결과'/f'{target}_predictions.csv',
            output/'주분석/홀드아웃결과'/f'{target}_predictions.csv',
            output/'탐색/전국'/f'{target}_expansion_predictions.csv',
            output/'탐색/서울'/f'{target}_expansion_predictions.csv',region='서울특별시')
        require(rows[target]['general_rows']==count and rows[target]['unknown_clusters']==unknown,
                'fixed test population/unknown clusters changed')
    require(before=={str(path.relative_to(output)):file_sha256(path) for path in paths},
            'saved outputs changed during identity verification')
    return dict(status='saved_prediction_identity_verified_not_scientific_approval',
        targets=rows,artifact_sha256=before,duplicate_comparison_note='basic and without_local_context use the same feature set; not independent findings')

def _launch_step(root,plan,step,output,state,should_stop,poll):
    folder=output/'감독기록';request=folder/(step['name']+'_request.json')
    spec=dict(root=str(root),freeze=state['freeze_manifest'],freeze_sha256=state['freeze_sha256'],
        output=str(output),step=step,run_id=state['run_id'],parent_pid=os.getpid())
    atomic_json(request,spec)
    paths=[str((root/plan['research_root']).resolve()),sysconfig.get_path('purelib')]
    payload=(f'import sys;sys.path[:0]={paths!r};'
        f'from rentlab.frozen_runner import child_main;child_main({str(request)!r},{file_sha256(request)!r})')
    env=os.environ.copy()
    for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):env[key]='2'
    env['PYTHONUTF8']='1'
    result=run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c',payload],cwd=root,
        env=env,log=folder/(step['name']+'.log'),marker=folder/(step['name']+'.start'),
        should_stop=should_stop,on_poll=poll)
    telemetry=folder/(step['name']+'_fits.json')
    result['completed_fits']=0
    if telemetry.is_file():
        fit=read_state_json(telemetry)
        require(fit.get('token')==state['run_id'],'child telemetry ownership differs')
        result['completed_fits']=fit['completed']
        if result['returncode']==0:
            require(fit.get('status')=='completed' and fit.get('expected')==step['fits'] and fit['completed']==step['fits'],
                    'child completed fit budget differs')
    elif result['returncode']==0:raise ValueError('successful child telemetry missing')
    return result

def execute(root,freeze,expected_sha256):
    root=Path(root).resolve();freeze=Path(freeze).resolve()
    plan=load_frozen_plan(root,freeze,expected_sha256)
    output=(root/plan['output_root']).resolve()
    require(not output.exists(),'new output folder required')
    contract=(root/plan['references']['contract_manifest']['path']).resolve()
    with RunLock(contract.parent/'.experiment.lock'):
        load_frozen_plan(root,freeze,expected_sha256)
        observed=_check_resources(root,plan)
        _check_runtime(plan)
        output.mkdir(parents=True,exist_ok=False);(output/'감독기록').mkdir()
        state_path=output/'학습진행.json'
        state=dict(run_id=uuid.uuid4().hex,pid=os.getpid(),status='running',stage='preflight',
            started_at=now(),freeze_manifest=str(freeze),freeze_sha256=expected_sha256,
            expected_model_fits=32,completed_model_fits=0,progress_unit='completed_outer_model_fit_calls_not_research_completion',
            research_completed=False,steps=[],resources=[observed])
        atomic_json(state_path,state)
        mirror=_dashboard_path(root)
        mirror.parent.mkdir(parents=True,exist_ok=True)
        def stop():
            if (output/'중지요청.json').exists():return True
            current=_read_state(state_path)
            mirrored=_read_state(mirror)
            return (current.get('run_id')!=state['run_id'] or current.get('status')=='stopped_by_user' or current.get('stage')=='stopped_by_user'
                or mirrored.get('run_id')!=state['run_id'] or mirrored.get('status')=='stopped_by_user')
        def save():
            if not _save_progress(state_path,state):raise KeyboardInterrupt('execution state ownership/stop changed')
            if not _mirror_progress(root,state):raise KeyboardInterrupt('dashboard execution ownership/stop changed')
        try:
            if mirror.exists():
                previous=mirror.read_bytes()
                (output/'감독기록/선행대시보드상태.json').write_bytes(previous)
                prior=json.loads(previous.decode('utf-8-sig'))
                require(isinstance(prior,dict),'prior dashboard state must be a JSON object')
                require(prior.get('status')!='running','another dashboard execution is running')
            atomic_json(mirror,{key:state[key] for key in ('run_id','status','stage')})
            save()
            for step in STEPS:
                if stop():raise KeyboardInterrupt('explicit execution stop')
                load_frozen_plan(root,freeze,expected_sha256,require_new_output=False)
                state['resources'].append(_check_resources(root,plan));state['stage']=step['name'];save()
                _check_runtime(plan)
                base=state['completed_model_fits']
                def poll(pid):
                    state['child_pid']=pid;state['updated_at']=now()
                    telemetry=output/'감독기록'/(step['name']+'_fits.json')
                    if telemetry.is_file():
                        fit=read_state_json(telemetry)
                        require(fit.get('token')==state['run_id'],'telemetry owner differs')
                        require(type(fit.get('completed')) is int and 0<=fit['completed']<=step['fits'],'invalid fit progress')
                        state['completed_model_fits']=base+fit['completed']
                    save()
                result=_launch_step(root,plan,step,output,state,stop,poll)
                state['steps'].append(dict(name=step['name'],**result));state['child_pid']=None
                if result['stopped'] or stop():raise KeyboardInterrupt('explicit execution stop')
                require(result['returncode']==0,'child failed: '+str(result['returncode']))
                require(result['completed_fits']==step['fits'],'fit budget differs')
                state['completed_model_fits']=base+result['completed_fits'];save()
                load_frozen_plan(root,freeze,expected_sha256,require_new_output=False)
            state['stage']='saved_output_identity_check';save()
            verification=_verify_outputs(root,plan,output)
            atomic_json(output/'결과행_검사.json',verification)
            load_frozen_plan(root,freeze,expected_sha256,require_new_output=False)
            _check_runtime(plan)
            if stop():raise KeyboardInterrupt('explicit execution stop')
            require(state['completed_model_fits']==32,'total fit budget differs')
            state.update(status='training_outputs_ready_for_review',stage='review_pending')
        except KeyboardInterrupt as error:
            state.update(status='stopped_by_user',stage='stopped_by_user',error=str(error))
        except BaseException as error:
            state.update(status='failed',stage='failed',error_type=type(error).__name__,error=str(error))
        finally:
            state['finished_at']=now()
            persistence_errors=[]
            def persist(call):
                try:return call()
                except Exception as error:
                    persistence_errors.append(type(error).__name__+': '+str(error));return False
            state_saved=persist(lambda:_save_progress(state_path,state))
            mirror_saved=persist(lambda:_mirror_progress(root,state))
            if not state_saved or not mirror_saved:
                terminal='failed' if persistence_errors else 'stopped_by_user'
                state.update(status=terminal,stage=terminal,
                             error='final state save refused: external stop or ownership changed')
                persist(lambda:_save_progress(state_path,state));persist(lambda:_mirror_progress(root,state))
            if persistence_errors:
                state.update(status='failed',stage='failed',persistence_errors=persistence_errors)
            atomic_json(output/'감독종료.json',state)
        return 0 if state['status']=='training_outputs_ready_for_review' else 130 if state['status']=='stopped_by_user' else 2

def child_main(request,expected_sha256):
    request=Path(request)
    require(file_sha256(request)==expected_sha256,'child request changed')
    spec=json.loads(request.read_text(encoding='utf8'));root=Path(spec['root']);output=Path(spec['output']);step=spec['step']
    require(spec['parent_pid']==os.getppid(),'child parent ownership differs')
    require(step in STEPS,'unplanned child step')
    plan=load_frozen_plan(root,spec['freeze'],spec['freeze_sha256'],require_new_output=False)
    require(output==(root/plan['output_root']).resolve(),'child output differs')
    contract=(root/plan['references']['contract_manifest']['path']).resolve()
    try:
        with RunLock(contract.parent/'.experiment.lock'):pass
    except RuntimeError:pass
    else:raise ValueError('supervisor shared lock missing')
    def stop():
        state=_read_state(output/'학습진행.json')
        mirrored=_read_state(_dashboard_path(root))
        return ((output/'중지요청.json').exists() or state.get('run_id')!=spec['run_id'] or state.get('status')!='running' or state.get('stage')!=step['name']
            or mirrored.get('run_id')!=spec['run_id'] or mirrored.get('status')=='stopped_by_user')
    if stop():raise KeyboardInterrupt('child stop before import')
    from . import engine, expansion
    from .experiment_runner import combine_results
    from .fit_telemetry import track_fits
    from .execution_environment import checked_threadpools
    from threadpoolctl import threadpool_limits
    folder=output/'감독기록'
    with threadpool_limits(limits=2):
        pools=checked_threadpools()
        runtime=_check_runtime(plan)
        atomic_json(folder/(step['name']+'_runtime.json'),dict(pid=os.getpid(),python=sys.version,
            executable=sys.executable,runtime_fingerprint=runtime,threadpools=pools,resources=_check_resources(root,plan)))
        with track_fits(folder/(step['name']+'_fits.json'),token=spec['run_id'],expected=step['fits'],
                        should_stop=stop,thread_check=checked_threadpools):
            if step['name'].startswith('primary_') and step['name']!='primary_combined':
                engine.run(output/step['output'],manifest=contract,holdout_region=step['holdout'])
            elif step['name']=='primary_combined':
                primary=output/'주분석'
                main=json.loads((primary/'결과/summary.json').read_text(encoding='utf8'))
                held=json.loads((primary/'홀드아웃결과/summary.json').read_text(encoding='utf8'))
                combine_results(primary,main,held,contract,'서울특별시')
            else:
                expansion.evaluate(contract,root/plan['references']['feature_manifest']['path'],
                    output/step['output'],mode='retrospective_snapshot',holdout=step['holdout'])
        checked_threadpools()
        _check_runtime(plan)
    if stop():raise KeyboardInterrupt('child stop after analysis')

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',required=True,type=Path);parser.add_argument('--freeze',required=True,type=Path)
    parser.add_argument('--sha256',required=True);parser.add_argument('--execute',action='store_true')
    args=parser.parse_args(argv)
    if not args.execute:
        print(json.dumps({'status':'planned','training_started':False,'steps':STEPS},ensure_ascii=False));return 0
    return execute(args.root,args.freeze,args.sha256)

if __name__=='__main__':raise SystemExit(main())
