"""Resume only exploratory stages from bound, normally completed primary checkpoints."""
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
    primary_source=root/plan["resume"]["output_root"]
    from .result_rows import compare_prediction_rows
    summaries={};paths=[]
    for step in STEPS:
        path=(primary_source if step['name'].startswith('primary_') else output)/step['output']/'summary.json';paths.append(path)
    for target in ('jeonse','monthly'):
        paths.extend([primary_source/'주분석/결과'/f'{target}_predictions.csv',
            primary_source/'주분석/홀드아웃결과'/f'{target}_predictions.csv',
            output/'탐색/전국'/f'{target}_expansion_predictions.csv',
            output/'탐색/서울'/f'{target}_expansion_predictions.csv'])
    before={str(path.relative_to(root)):file_sha256(path) for path in paths}
    _assert_reused_hashes(root,plan,before)
    for step in STEPS:
        path=(primary_source if step['name'].startswith('primary_') else output)/step['output']/'summary.json'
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
        rows[target]=compare_prediction_rows(primary_source/'주분석/결과'/f'{target}_predictions.csv',
            primary_source/'주분석/홀드아웃결과'/f'{target}_predictions.csv',
            output/'탐색/전국'/f'{target}_expansion_predictions.csv',
            output/'탐색/서울'/f'{target}_expansion_predictions.csv',region='서울특별시')
        require(rows[target]['general_rows']==count and rows[target]['unknown_clusters']==unknown,
                'fixed test population/unknown clusters changed')
    require(before=={str(path.relative_to(root)):file_sha256(path) for path in paths},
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
        f'from rentlab.resume_runner import traced_child_main;traced_child_main({str(request)!r},{file_sha256(request)!r})')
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
    reused=_validate_resume(root,plan,verify_payload=False)
    output=(root/plan['output_root']).resolve()
    require(not output.exists(),'new output folder required')
    contract=(root/plan['references']['contract_manifest']['path']).resolve()
    with RunLock(contract.parent/'.experiment.lock'):
        load_frozen_plan(root,freeze,expected_sha256)
        _validate_resume(root,plan,verify_payload=True)
        observed=_check_resources(root,plan)
        _check_runtime(plan)
        output.mkdir(parents=True,exist_ok=False);(output/'감독기록').mkdir()
        state_path=output/'학습진행.json'
        state=dict(run_id=uuid.uuid4().hex,pid=os.getpid(),status='running',stage='preflight',
            started_at=now(),freeze_manifest=str(freeze),freeze_sha256=expected_sha256,
            expected_model_fits=32,completed_model_fits=16,reused_model_fits=16,new_model_fits=0,expected_new_model_fits=16,progress_unit='completed_outer_model_fit_calls_not_research_completion',
            research_completed=False,steps=reused,resources=[observed],resume_source=plan["resume"])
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
                require(prior.get('status') not in ('running','paused','pausing','recovery_required','stop_requested','stopped_by_user','stopped'),'another execution or explicit user control prevents launch')
            atomic_json(mirror,{key:state[key] for key in ('run_id','status','stage')})
            save()
            for step in STEPS[3:]:
                _validate_resume(root,plan,verify_payload=False)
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
                        state['completed_model_fits']=base+fit['completed'];state['new_model_fits']=state['completed_model_fits']-16
                    save()
                result=_launch_step(root,plan,step,output,state,stop,poll)
                state['steps'].append(dict(name=step['name'],**result));state['child_pid']=None
                if result['stopped'] or stop():raise KeyboardInterrupt('explicit execution stop')
                require(result['returncode']==0,'child failed: '+str(result['returncode']))
                require(result['completed_fits']==step['fits'],'fit budget differs')
                state['completed_model_fits']=base+result['completed_fits'];state['new_model_fits']=state['completed_model_fits']-16;save()
                load_frozen_plan(root,freeze,expected_sha256,require_new_output=False)
            state['stage']='saved_output_identity_check';save()
            _validate_resume(root,plan,verify_payload=False)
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
    _phase_event(spec,'import_begin')
    from . import engine, expansion
    _install_checked_join(spec,expansion)
    _install_phase_wrappers(spec,engine,expansion)
    _phase_event(spec,'import_complete')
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


def _validate_resume(root,plan,verify_payload=True):
    import copy
    binding=plan.get('resume',{});source=(root/binding['output_root']).resolve()
    require(source==root/'실제 실험/14차/최종실험_3' and source!=root/plan['output_root'],'invalid resume source')
    for part in [source,*source.parents]:require(not part.is_symlink() and not part.is_junction(),'resume source link refused')
    old_path=root/binding['freeze']['path']
    require(file_sha256(old_path)==binding['freeze']['sha256'],'original freeze changed')
    old=json.loads(old_path.read_text(encoding='utf-8-sig'))
    for key in ('schema_version','status','training_authorized','mode','approved_features','protocol','research_root','resource_policy','runtime_fingerprint'):
        require(old[key]==plan[key],'resume scientific/runtime condition changed: '+key)
    require(all(plan['code_sha256'].get(k)==v for k,v in old['code_sha256'].items()),'previous research code changed')
    require(set(plan['code_sha256'])-set(old['code_sha256'])=={'rentlab/resume_runner.py','rentlab/indexed_feature_join.py'},'unexpected new research code')
    require(all(plan['references'].get(k)==v for k,v in old['references'].items()),'previous references changed')
    require(plan['frozen_dependencies'][:len(old['frozen_dependencies'])]==old['frozen_dependencies'],'previous dependency binding changed')
    terminal_path=source/'감독종료.json'
    require(file_sha256(terminal_path)==binding['terminal']['sha256'],'source terminal changed')
    terminal=read_state_json(terminal_path)
    require(terminal.get('status')=='failed' and terminal.get('run_id')==binding['run_id'],'source terminal/run changed')
    require(terminal.get('freeze_sha256')==binding['freeze']['sha256'] and old['output_root']==binding['output_root'],'source freeze/output differs')
    require(terminal.get('completed_model_fits')==16,'source completed budget differs')
    require(len(terminal.get('steps',[]))==4 and terminal['steps'][3].get('name')=='exploratory_general' and terminal['steps'][3].get('returncode')==3221225477 and terminal['steps'][3].get('completed_fits')==0 and not terminal['steps'][3].get('stopped'),'source failure is not the reviewed native boundary')
    guards=binding.get('additional_control_guards',[])
    require([g.get('path') for g in guards]==['공개 검토 기록/새 연구 14차/대시보드_실험제어_5/제어상태.json','공개 검토 기록/새 연구 14차/대시보드_실험제어_6/제어상태.json'],'latest control guards missing')
    for guard in guards:
        journal=read_state_json(root/guard['path'])
        require(journal.get('run_id')==guard['run_id'] and journal.get('status')=='running' and not journal.get('targets') and not journal.get('intent'),'latest user control blocks recovery')
    ledger=read_state_json(root/binding['control_ledger'])
    require(ledger.get('run_id')==binding['run_id'] and ledger.get('status')=='running' and not ledger.get('targets') and not ledger.get('intent'),'explicit pause/stop or unresolved control blocks recovery')
    index_ref=binding['index'];require(file_sha256(root/index_ref['path'])==index_ref['sha256'],'checkpoint index changed')
    index=read_state_json(root/index_ref['path']);reused=[]
    require(len(binding['stages'])==3,'exact three completed stages required')
    for step,ref in zip(STEPS[:3],binding['stages']):
        receipt_path=(root/ref['path']).resolve()
        for part in [receipt_path,*receipt_path.parents]:require(not part.is_symlink() and not part.is_junction(),'receipt link refused')
        require(receipt_path.is_relative_to(root/'복구 체크포인트/14차/최종실험_3'),'receipt outside fixed store')
        require(file_sha256(receipt_path)==ref['sha256'],'stage receipt changed')
        require(any(Path(x['path']).resolve()==receipt_path and x['sha256']==ref['sha256'] for x in index.values()),'receipt not registered')
        receipt=read_state_json(receipt_path)
        matches=[x for x in terminal['steps'] if x['name']==step['name']]
        evidence=receipt.get('completion_evidence')
        if evidence is None:
            require(step['name']=='primary_general' and len(matches)==1,'legacy completion proof only allowed for original primary general')
            require(read_state_json(source/step['output']/'summary.json').get('status')=='completed','legacy primary summary not complete')
            evidence=matches[0]
        require(len(matches)==1 and matches[0]==evidence and evidence.get('returncode')==0 and evidence.get('stopped') is False and evidence.get('completed_fits')==step['fits'],'stage completion proof differs')
        cfg=receipt['contract']['config']
        require(cfg['run_id']==binding['run_id'] and cfg['stage']==step['name'] and cfg['freeze_sha256']==binding['freeze']['sha256'],'receipt ownership differs')
        folder=source/step['output']
        require(receipt.get('status')=='complete' and receipt.get('kind')=='stage' and Path(receipt['source']).resolve()==folder.resolve(),'receipt source differs')
        names=['summary.json']+([] if step['fits']==0 else [f'{target}_predictions.csv' for target in ('jeonse','monthly')])
        for name in names:
            payload=folder/name;entry=receipt['files'][name]
            for part in [payload,*payload.parents]:require(not part.is_symlink() and not part.is_junction(),'payload link refused')
            require(payload.is_file() and not payload.is_symlink() and payload.stat().st_size==entry['bytes'],'reused payload unavailable')
            if verify_payload:require(file_sha256(payload)==entry['sha256'],'reused scientific output changed')
        reused.append(dict(copy.deepcopy(evidence),reused_checkpoint=True,source_output=str(source)))
    return reused

def _assert_reused_hashes(root,plan,current):
    source=root/plan['resume']['output_root']
    for step,ref in zip(STEPS[:3],plan['resume']['stages']):
        receipt=read_state_json(root/ref['path'])
        names=['summary.json']+([] if step['fits']==0 else [f'{target}_predictions.csv' for target in ('jeonse','monthly')])
        for name in names:
            key=str((source/step['output']/name).relative_to(root))
            require(current.get(key)==receipt['files'][name]['sha256'],'reused output differs from sealed receipt at final verification')

def _phase_event(spec,phase,**values):
    folder=Path(spec['output'])/'감독기록'
    with (folder/(spec['step']['name']+'_phases.jsonl')).open('a',encoding='utf8') as stream:
        stream.write(json.dumps(dict(at=now(),pid=os.getpid(),phase=phase,**values),ensure_ascii=False)+'\n');stream.flush()

def _install_checked_join(spec,expansion):
    from .indexed_feature_join import join_features,verify_selection
    def checked(contracts,observations,mode='strict_asof',key_column='cluster_id'):
        result,audit=join_features(contracts,observations,mode,key_column)
        _phase_event(spec,'scalar_oracle_begin')
        verified=verify_selection(contracts,observations,result,mode,key_column)
        require(len(contracts)==2857449 and contracts.cluster_id.isna().sum()==31,'fixed eligible population differs')
        expected={'matched_rows':2827395,'unmatched_rows':30054}
        actual=audit.get('features',{}).get('regional_store_count',{})
        require(set(audit['features'])=={'regional_store_count'} and all(actual.get(k)==v for k,v in expected.items()),'fixed feature population differs')
        root=Path(spec['root']);plan=read_state_json(spec['freeze']);report=read_state_json(root/plan['references']['join_report']['path'])
        windows={'train':('2022-01-01','2023-12-31'),'validation':('2024-01-01','2024-06-30'),'calibration':('2024-07-01','2024-12-31'),'test':('2025-01-01','2025-12-31')}
        matched=result.regional_store_count.notna()
        entries=report['by_split_target'];expected_keys={(split,target) for split in windows for target in ('jeonse','monthly')}
        require(len(entries)==8 and {(row['split'],row['target']) for row in entries}==expected_keys,'exact eight split-target checks required')
        for entry in entries:
            lo,hi=windows[entry['split']];mask=contracts.date.between(lo,hi)&(contracts.rent.eq(0) if entry['target']=='jeonse' else contracts.rent.gt(0))
            require(int(mask.sum())==entry['eligible_rows'] and int((mask&matched).sum())==entry['matched_rows'] and int((mask&~matched).sum())==entry['unmatched_rows'] and int((mask&contracts.cluster_id.isna()).sum())==entry['unknown_cluster_rows'],'fixed split/target join population differs')
        verified.update(known_split_counts_equal=True,unknown_clusters_preserved=31,fit_started=False)
        atomic_json(Path(spec['output'])/'감독기록'/(spec['step']['name']+'_join_verification.json'),verified)
        _phase_event(spec,'scalar_oracle_end',fingerprint=verified['selected_value_record_missing_sha256'])
        return result,audit
    expansion.join_features=checked


def _install_phase_wrappers(spec,engine,expansion):
    import functools,time
    def wrap(module,name):
        original=getattr(module,name)
        @functools.wraps(original)
        def traced(*args,**kwargs):
            _phase_event(spec,name+'_begin');start=time.monotonic()
            result=original(*args,**kwargs)
            _phase_event(spec,name+'_end',seconds=time.monotonic()-start)
            return result
        setattr(module,name,traced)
    for module,name in ((engine,'read_manifest'),(engine,'prepare'),(expansion,'validate_feature_manifest'),(expansion,'join_features'),(expansion,'run_comparison')):wrap(module,name)

def traced_child_main(request,expected_sha256):
    import faulthandler
    faulthandler.enable(all_threads=True)
    return child_main(request,expected_sha256)


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',required=True,type=Path);parser.add_argument('--freeze',required=True,type=Path)
    parser.add_argument('--sha256',required=True);parser.add_argument('--execute',action='store_true')
    args=parser.parse_args(argv)
    if not args.execute:
        print(json.dumps({'status':'planned','training_started':False,'steps':STEPS},ensure_ascii=False));return 0
    return execute(args.root,args.freeze,args.sha256)

if __name__=='__main__':raise SystemExit(main())
