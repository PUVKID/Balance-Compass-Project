"""Supervisor controls use fake child operations, never real research data/models."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from rentlab.frozen_runner import execute
from rentlab.runtime import atomic_json, RunLock

class SupervisorTests(unittest.TestCase):
    def test_nonobject_state_or_mirror_preserves_parent_terminal_receipt(self):
        from rentlab.frozen_runner import _dashboard_path
        for which in ('state','mirror'):
            with tempfile.TemporaryDirectory() as folder:
                p=Path(folder)
                def child(root,plan,step,output,state,should_stop,poll):
                    target=output/'학습진행.json' if which=='state' else _dashboard_path(root)
                    atomic_json(target,[])
                    return dict(returncode=7,stopped=False,pid=123,completed_fits=0)
                self.assertEqual(self.exercise(p,child),2)
                self.assertEqual(json.loads((p/'new/감독종료.json').read_text(encoding='utf8'))['status'],'failed')

    def test_runtime_changed_during_final_output_verification_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);changed=False
            def runtime(plan):
                if changed:raise ValueError('runtime changed')
                return {}
            def verification(*args):
                nonlocal changed
                changed=True;return {}
            def child(root,plan,step,output,state,should_stop,poll):
                return dict(returncode=0,stopped=False,pid=123,completed_fits=step['fits'])
            self.assertEqual(self.exercise(p,child,runtime=runtime,verification=verification),2)
            self.assertEqual(json.loads((p/'new/감독종료.json').read_text(encoding='utf8'))['status'],'failed')

    def test_corrupt_external_state_preserves_parent_failure_receipt(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            def child(root,plan,step,output,state,should_stop,poll):
                (output/'학습진행.json').write_text('{broken',encoding='utf8')
                return dict(returncode=7,stopped=False,pid=123,completed_fits=0)
            self.assertEqual(self.exercise(p,child),2)
            terminal=json.loads((p/'new/감독종료.json').read_text(encoding='utf8'))
            self.assertEqual(terminal['status'],'failed')
            self.assertEqual((p/'new/학습진행.json').read_text(),'{broken')

    def test_runtime_fingerprint_missing_or_changed_is_rejected(self):
        from rentlab.frozen_runner import _check_runtime,runtime_fingerprint
        fingerprint=runtime_fingerprint()
        self.assertEqual(_check_runtime({'runtime_fingerprint':fingerprint}),fingerprint)
        with self.assertRaises(ValueError):_check_runtime({})
        changed=dict(fingerprint,executable_sha256='0'*64)
        with self.assertRaises(ValueError):_check_runtime({'runtime_fingerprint':changed})

    def test_dashboard_mirror_is_sanitized_and_external_stop_preserved(self):
        from rentlab.frozen_runner import _mirror_progress,_dashboard_path
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);path=_dashboard_path(p);path.parent.mkdir(parents=True)
            state={'run_id':'owned','status':'running','stage':'primary_general','expected_model_fits':32,
                'completed_model_fits':4,'progress_unit':'completed_outer_model_fit_calls_not_research_completion',
                'private_input':'must_not_publish'}
            atomic_json(path,{'run_id':'owned','status':'running'})
            self.assertTrue(_mirror_progress(p,state))
            saved=json.loads(path.read_text());self.assertEqual(saved['completed_model_fits'],4)
            self.assertNotIn('private_input',saved)
            atomic_json(path,{'run_id':'owned','status':'stopped_by_user'})
            self.assertFalse(_mirror_progress(p,state));self.assertEqual(json.loads(path.read_text())['status'],'stopped_by_user')

    def test_final_save_refusal_cannot_report_success(self):
        from rentlab.runtime import save_owned_state
        for reason in ('stop','foreign_owner'):
            with tempfile.TemporaryDirectory() as folder:
                p=Path(folder)
                def final_race(path,state):
                    if state['status']=='training_outputs_ready_for_review':
                        other=dict(state)
                        if reason=='stop':other['status']='stopped_by_user'
                        else:other['run_id']='different_owner'
                        atomic_json(path,other);return False
                    return save_owned_state(path,state)
                def child(root,plan,step,output,state,should_stop,poll):
                    return dict(returncode=0,stopped=False,pid=123,completed_fits=step['fits'])
                with patch('rentlab.frozen_runner.save_owned_state',side_effect=final_race):
                    self.assertEqual(self.exercise(p,child),130)
                terminal=json.loads((p/'new/감독종료.json').read_text(encoding='utf8'))
                self.assertEqual(terminal['status'],'stopped_by_user')
                saved=json.loads((p/'new/학습진행.json').read_text(encoding='utf8'))
                self.assertEqual(saved['status'],'stopped_by_user') if reason=='stop' else self.assertEqual(saved['run_id'],'different_owner')

    def test_summary_changed_before_first_hash_not_approved(self):
        from rentlab.frozen_runner import _verify_outputs,STEPS
        from rentlab.frozen_execution import file_sha256
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);output=root/'out';output.mkdir()
            contract=root/'contracts.json';feature=root/'feature.json';feature.write_text(json.dumps({'sha256':'fixed'}))
            plan={'references':{'contract_manifest':{'path':str(contract)},'feature_manifest':{'path':str(feature)}}}
            for step in STEPS:
                target=output/step['output'];target.mkdir(parents=True)
                summary={'mode':'REAL','provenance':{'manifest':str(contract),'sources':[{'sha256':'fixed'}]},'holdout_region':step['holdout']}
                if step['name'].startswith('exploratory'):
                    summary.update(evaluation_mode='retrospective_snapshot',inference_role='exploratory',feature_sha256='fixed',join_audit={'features':{'regional_store_count':{'matched_rows':2827395,'unmatched_rows':30054}}})
                atomic_json(target/'summary.json',summary)
                for name in ('jeonse_predictions.csv','monthly_predictions.csv','jeonse_expansion_predictions.csv','monthly_expansion_predictions.csv'):(target/name).write_text('controlled fixture')
            first=output/'주분석/결과/summary.json';changed=False
            def race(path):
                nonlocal changed
                if not changed:
                    summary=json.loads(first.read_text());summary['mode']='SYNTHETIC';atomic_json(first,summary);changed=True
                return file_sha256(path)
            def rows(*args,**kwargs):
                return {'general_rows':372671 if 'jeonse' in str(args[0]) else 377571,'unknown_clusters':3 if 'jeonse' in str(args[0]) else 1}
            with patch('rentlab.frozen_runner.file_sha256',side_effect=race),patch('rentlab.result_rows.compare_prediction_rows',side_effect=rows):
                with self.assertRaises(ValueError):_verify_outputs(root,plan,output)

    def test_32_outer_fit_budget_using_actual_loops_and_fake_estimators(self):
        import numpy as np
        from sklearn.base import BaseEstimator
        from sklearn.pipeline import Pipeline
        from rentlab import engine,expansion
        from rentlab.fit_telemetry import track_fits
        class Controlled(BaseEstimator):
            def fit(self,x,y):self.value_=float(np.mean(y));return self
            def predict(self,x):return np.full(len(x),self.value_)
        def candidates(numeric):
            return {name:Pipeline([('model',Controlled())]) for name in ('ridge','hist_gradient_boosting')}
        data,_=engine.prepare(engine.synthetic_data())
        data['region']=np.where(data['region'].str.endswith('지역0'),'서울특별시 강남구','부산광역시 중구')
        data['cluster_id']='CONTROLLED_SYNTHETIC_ONLY';data['regional_store_count']=1;data['regional_store_count__missing']=0
        with tempfile.TemporaryDirectory() as folder,patch.object(engine,'ai_candidates',side_effect=candidates):
            counts=[]
            for role,holdout in [('primary',None),('primary','서울특별시'),('exploratory',None),('exploratory','서울특별시')]:
                p=Path(folder)/(str(len(counts))+'.json')
                with track_fits(p,token='synthetic_control_only',expected=8,should_stop=lambda:False):
                    for target,mask in [('jeonse',data.rent.eq(0)),('monthly',data.rent.gt(0))]:
                        if role=='primary':engine.fit_target(data.loc[mask],target,holdout)
                        else:expansion.run_comparison(data.loc[mask],target,{'local_context':['regional_store_count']},holdout)
                counts.append(json.loads(p.read_text())['completed'])
            self.assertEqual(counts,[8,8,8,8]);self.assertEqual(sum(counts),32)

    def test_base_child_can_load_native_libraries_with_two_threads_without_fit(self):
        import os,sys,sysconfig
        from rentlab.owned_child import run_owned_child
        research=Path(__file__).resolve().parents[1]
        paths=[str(research),sysconfig.get_path('purelib')]
        code=(f'import sys;sys.path[:0]={paths!r};from rentlab import engine;'
              'from threadpoolctl import threadpool_limits;from rentlab.execution_environment import checked_threadpools;'
              '\nwith threadpool_limits(limits=2):print(len(checked_threadpools()))')
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            result=run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c',code],cwd=p,
                env=os.environ.copy(),log=p/'log',marker=p/'start',should_stop=lambda:False,poll_seconds=.1)
            self.assertEqual(result['returncode'],0,(p/'log').read_text(encoding='utf8'))
            self.assertGreater(int((p/'log').read_text()),0)

    def setup_root(self,p):
        (p/'contracts').mkdir();(p/'research').mkdir()
        return {'output_root':'new','research_root':'research','resource_policy':{},
            'references':{'contract_manifest':{'path':'contracts/manifest.json'}}}
    def exercise(self,p,child,runtime=None,verification=None):
        plan=self.setup_root(p)
        with patch('rentlab.frozen_runner.load_frozen_plan',return_value=plan),\
             patch('rentlab.frozen_runner._check_runtime',side_effect=runtime or (lambda plan:{})),\
             patch('rentlab.frozen_runner._check_resources',return_value={'available_memory_bytes':1}),\
             patch('rentlab.frozen_runner._launch_step',side_effect=child),\
             patch('rentlab.frozen_runner._verify_outputs',side_effect=verification or (lambda *args:{'saved_rows_verified':True})):
            return execute(p,p/'freeze','a'*64)
    def test_all_steps_share_lock_and_end_review_pending(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);calls=[]
            def child(root,plan,step,output,state,should_stop,poll):
                self.assertFalse(should_stop())
                with self.assertRaises(RuntimeError):
                    with RunLock(p/'contracts/.experiment.lock'):pass
                calls.append(step['name']);poll(123)
                return {'returncode':0,'stopped':False,'pid':123,'completed_fits':step['fits']}
            self.assertEqual(self.exercise(p,child),0)
            state=json.loads((p/'new/학습진행.json').read_text(encoding='utf8'))
            self.assertEqual(len(calls),5);self.assertEqual(state['completed_model_fits'],32)
            self.assertEqual(state['status'],'training_outputs_ready_for_review')
            self.assertFalse(state['research_completed'])
    def test_native_exit_stops_next_steps_and_parent_is_failed(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);calls=[]
            def child(*args):calls.append(1);return {'returncode':3221225477,'stopped':False,'pid':123,'completed_fits':0}
            self.assertEqual(self.exercise(p,child),2)
            state=json.loads((p/'new/학습진행.json').read_text(encoding='utf8'))
            self.assertEqual(len(calls),1);self.assertEqual(state['status'],'failed')
            self.assertEqual(state['steps'][0]['returncode'],3221225477)
    def test_explicit_stop_preserves_stop_state_and_halts(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);calls=[]
            def child(root,plan,step,output,state,should_stop,poll):
                calls.append(1);atomic_json(output/'중지요청.json',{'requested':True})
                self.assertTrue(should_stop())
                return {'returncode':130,'stopped':True,'pid':123,'completed_fits':0}
            self.assertEqual(self.exercise(p,child),130)
            self.assertEqual(len(calls),1)
            self.assertEqual(json.loads((p/'new/학습진행.json').read_text(encoding='utf8'))['status'],'stopped_by_user')
    def test_resource_refusal_before_output_and_existing_output_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);plan=self.setup_root(p)
            with patch('rentlab.frozen_runner.load_frozen_plan',return_value=plan),\
                 patch('rentlab.frozen_runner._check_resources',side_effect=ValueError('insufficient resource')):
                with self.assertRaisesRegex(ValueError,'insufficient'):execute(p,p/'freeze','a'*64)
            self.assertFalse((p/'new').exists())
            (p/'new').mkdir();(p/'new/keep').write_text('preserve')
            with patch('rentlab.frozen_runner.load_frozen_plan',return_value=plan):
                with self.assertRaises(ValueError):execute(p,p/'freeze','a'*64)
            self.assertEqual((p/'new/keep').read_text(),'preserve')

if __name__=='__main__':unittest.main()
