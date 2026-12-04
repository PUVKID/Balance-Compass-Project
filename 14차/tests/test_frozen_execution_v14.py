"""Controlled files only: no contract replay, model fit, or external source acquisition."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from rentlab.runtime import research_code_snapshot
from rentlab.frozen_execution import load_frozen_plan, check_resources


class FrozenExecutionTests(unittest.TestCase):
    def fixture(self, root):
        research=root/'research';(research/'rentlab').mkdir(parents=True)
        (research/'rentlab/module.py').write_text('VALUE=1\n')
        for name in ('engine.py','input_contracts.py','feature_store.py','vintage_counts.py'):
            (research/'rentlab'/name).write_text('# Controlled, never imported: '+name+'\n')
        binary=research/'rust_money/target/release/bc-money.exe';binary.parent.mkdir(parents=True)
        binary.write_bytes(b'controlled binary; never executed')
        def write(name, data):
            p=root/name;p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(json.dumps(data),encoding='utf8')
            return {'path':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
        def text(name,content):
            p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding='utf8')
            return {'path':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
        observation=text('observations.csv','entity_key,feature,value\ncontrolled,regional_store_count,1\n')
        source=text('aggregate.csv','snapshot,district_code,district_names,store_rows\n20211231,11110,controlled,1\n')
        contract_files=[]
        for i in range(48):
            ref=text(f'contract_{i:02}.csv',f'controlled fixture {i}\n')
            contract_files.append(dict(ref,rows=4845039 if i==0 else 1))
        descriptor={'status':'verified_feature_snapshot','features':['regional_store_count'],
          **observation,
          'key_column':'region','allowed_modes':['retrospective_snapshot'],
          'sources':[{'source_id':'SBIZ_COUNT_20211231','status':'verified_derived_snapshot',
            **source,'derived_lineage':{'references':{}}}]}
        report={'status':'actual_feature_store_join_checked_not_training_approval',
          'raw_rows':4845086,'eligible_rows':2857449,'strict_asof_matched_rows':0,'unknown_cluster_rows':31,
          'original_columns_preserved':True,'missing_candidates_not_zero_filled':True,'held_statistics_absent':True}
        refs={'feature_manifest':write('feature.json',descriptor),'join_report':write('join.json',report),
          'hold_register':write('holds.json',{'holds':[{'id':x} for x in (
            'REB_MONTHLY_REGION_CODE_DISAGREEMENT','UNSOLD_2025_COMPLETED_TOTAL_DISAGREEMENT',
            'SBIZ_SINGLE_20241231_NOT_ASOF','SBIZ_TEMPORAL_MISSING_COMPONENTS_AND_PUBLICATION')]}),
          'contract_manifest':write('contracts.json',{'rows':4845086,'files':contract_files}),
          'protected_stop':write('실제 실험/1차/학습진행.json',{'status':'stopped_by_user'})}
        # Controlled files cannot reproduce the real preserved history's cryptographic digest.
        # Only this test instance substitutes the constant; no actual preflight is patched.
        protected=patch('rentlab.frozen_execution.PROTECTED_STOP_SHA256',refs['protected_stop']['sha256'])
        protected.start();self.addCleanup(protected.stop)
        consumed=[refs[k] for k in ('contract_manifest','feature_manifest','hold_register')]+[observation,source]+contract_files
        for p in sorted(research.rglob('*')):
            if p.is_file():consumed.append({'path':str(p.relative_to(root)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
        report['parsed_input_sha256']={r['path']:r['sha256'] for r in consumed}
        refs['join_report']=write('join.json',report)
        refs['join_review']=write('review.json',{'verdict':'PASS','open_actionable_findings':[],
          'input_code_report_sha256':{refs[k]['path']:refs[k]['sha256'] for k in ('join_report','feature_manifest','contract_manifest')}})
        for role in ('science_hypotheses','science_bib','science_design','science_formulas'):
            p=root/(role+'.md');p.write_text('Controlled scientific document\n',encoding='utf8')
            refs[role]={'path':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
        plan={'schema_version':1,'status':'frozen_execution_conditions','training_authorized':True,
          'research_root':'research','output_root':'실제 실험/14차/new','mode':'retrospective_snapshot',
          'approved_features':['regional_store_count'],'references':refs,'frozen_dependencies':[],
          'code_sha256':research_code_snapshot(research),
          'protocol':{'hypotheses':8,'evaluations':15,'alpha':0.1,'family_size':15,
            'conformal_alpha':0.1,'exploratory_confidence':0.95,'exploratory_family_adjustment':'none_pointwise',
            'hgb_random_state':42,'bootstrap_seed':20261126,'bootstrap_replicates':9999,
            'train':'2022-01-01/2023-12-31','validation':'2024-01-01/2024-06-30',
            'calibration':'2024-07-01/2024-12-31','test':'2025-01-01/2025-12-31',
            'holdout_region':'서울특별시'},
          'resource_policy':{'cpu_threads':2,'project_model_concurrency':1,
            'min_available_memory_bytes':16*1024**3,'min_free_disk_bytes':20*1024**3}}
        return plan,write

    def save(self, root, plan):
        p=root/'freeze.json';p.write_text(json.dumps(plan),encoding='utf8')
        return p,hashlib.sha256(p.read_bytes()).hexdigest()

    def test_valid_gate_is_read_only_and_digest_is_external(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);plan,_=self.fixture(root);p,h=self.save(root,plan)
            self.assertEqual(load_frozen_plan(root,p,h)['approved_features'],['regional_store_count'])
            self.assertFalse((root/plan['output_root']).exists())
            with self.assertRaises(ValueError):load_frozen_plan(root,p,'0'*64)

    def test_unapproved_feature_or_strict_mode_rejected(self):
        for mutation in ('mode','feature','source'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,write=self.fixture(root)
                if mutation=='mode':plan['mode']='strict_asof'
                else:
                    descriptor=json.loads((root/'feature.json').read_text())
                    if mutation=='feature':descriptor['features'].append('completed_unsold')
                    else:descriptor['sources'][0]['source_id']='HIRA_FACILITIES'
                    plan['references']['feature_manifest']=write('feature.json',descriptor)
                p,h=self.save(root,plan)
                with self.assertRaises(ValueError):load_frozen_plan(root,p,h)

    def test_changed_dependency_or_code_rejected(self):
        for name in ('feature.json','research/rentlab/module.py'):
            with self.subTest(name=name),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,_=self.fixture(root);p,h=self.save(root,plan)
                (root/name).write_text('changed')
                with self.assertRaises(ValueError):load_frozen_plan(root,p,h)

    def test_existing_output_and_outside_paths_rejected(self):
        for mutation in ('existing','escape','review'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,write=self.fixture(root)
                if mutation=='existing':(root/plan['output_root']).mkdir(parents=True)
                elif mutation=='escape':plan['output_root']='../escape'
                else:plan['references']['join_review']=write('review.json',{'verdict':'PASS','open_actionable_findings':[], 'input_code_report_sha256':{}})
                p,h=self.save(root,plan)
                with self.assertRaises(ValueError):load_frozen_plan(root,p,h)

    def test_failed_integration_or_changed_protocol_rejected(self):
        for mutation in ('rows','preservation','seed','stop'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,write=self.fixture(root)
                if mutation=='seed':plan['protocol']['hgb_random_state']=7
                elif mutation=='stop':plan['references']['protected_stop']=write('실제 실험/1차/학습진행.json',{'status':'running'})
                else:
                    report=json.loads((root/'join.json').read_text())
                    report['eligible_rows' if mutation=='rows' else 'original_columns_preserved']=0
                    plan['references']['join_report']=write('join.json',report)
                p,h=self.save(root,plan)
                with self.assertRaises(ValueError):load_frozen_plan(root,p,h)

    def test_resource_shortfall_rejects_without_model(self):
        policy={'cpu_threads':2,'project_model_concurrency':1,
          'min_available_memory_bytes':16*1024**3,'min_free_disk_bytes':20*1024**3}
        check_resources(policy,available_memory_bytes=17*1024**3,free_disk_bytes=21*1024**3)
        for memory,disk in ((15,21),(17,19)):
            with self.assertRaises(ValueError):
                check_resources(policy,available_memory_bytes=memory*1024**3,free_disk_bytes=disk*1024**3)

    def test_old_round_output_or_weakened_resource_policy_rejected(self):
        for mutation in ('old_round','missing_policy','weakened_policy'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,_=self.fixture(root)
                if mutation=='old_round':plan['output_root']='실제 실험/1차/new'
                elif mutation=='missing_policy':plan.pop('resource_policy')
                else:plan['resource_policy']['min_available_memory_bytes']=1
                p,h=self.save(root,plan)
                with self.assertRaises(ValueError):load_frozen_plan(root,p,h)

    def test_science_scope_and_all_four_documents_are_required(self):
        for mutation in ('missing_document','exploratory_ci','conformal_alpha'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,_=self.fixture(root)
                if mutation=='missing_document':plan['references'].pop('science_bib')
                elif mutation=='exploratory_ci':plan['protocol']['exploratory_confidence']=0.9
                else:plan['protocol']['conformal_alpha']=0.05
                p,h=self.save(root,plan)
                with self.assertRaisesRegex(ValueError,'scientific|protocol'):load_frozen_plan(root,p,h)

    def test_observation_closure_is_checked_even_with_empty_manual_dependencies(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);plan,_=self.fixture(root);p,h=self.save(root,plan)
            (root/'observations.csv').write_text('changed')
            with self.assertRaisesRegex(ValueError,'changed|missing|closure'):load_frozen_plan(root,p,h)

    def test_reviewed_consumed_code_and_contract_cannot_be_rebased(self):
        for mutation in ('code','contract'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as folder:
                root=Path(folder);plan,write=self.fixture(root)
                if mutation=='code':
                    (root/'research/rentlab/engine.py').write_text('# changed consumer\n')
                    plan['code_sha256']=research_code_snapshot(root/'research')
                else:
                    manifest=json.loads((root/'contracts.json').read_text())
                    manifest['snapshot_id']='different snapshot with same row count'
                    plan['references']['contract_manifest']=write('contracts.json',manifest)
                p,h=self.save(root,plan)
                with self.assertRaisesRegex(ValueError,'changed|consum|bind|conflicting'):load_frozen_plan(root,p,h)

    def test_real_protected_stop_cannot_be_replaced_with_another_json(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);plan,write=self.fixture(root)
            write('실제 실험/1차/학습진행.json',{'status':'running'})
            plan['references']['protected_stop']=write('other_stop.json',{'status':'stopped_by_user'})
            p,h=self.save(root,plan)
            with self.assertRaisesRegex(ValueError,'protected|stop'):load_frozen_plan(root,p,h)

if __name__=='__main__':unittest.main()
