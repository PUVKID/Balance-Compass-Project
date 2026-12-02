import copy,importlib,importlib.util,unittest

class ResearchReadinessV13(unittest.TestCase):
    def checker(self):
        self.assertIsNotNone(importlib.util.find_spec('rentlab.research_readiness'),'학습 없는 연구 준비 검사 모듈 필요')
        return importlib.import_module('rentlab.research_readiness').assess_audit
    def fixture(self):
        return dict(status='full_input_audit_not_experiment_approval',lineage_rows=80,lineage_months=48,
            original_fields_equal=True,source_row_ids_equal=True,cluster_ids_equal=True,
            included_rows=80,excluded_by_reason={},model_training_executed=False,stop_state_unchanged=True,
            by_split={f'{t}/{s}':dict(n=10,clusters=2,cluster_missing=0) for t in ('jeonse','monthly') for s in ('train','validation','calibration','test')})
    def test_missing_audit_is_blocked_without_training(self):
        r=self.checker()(None)
        self.assertEqual(r['status'],'missing_audit');self.assertFalse(r['training_started']);self.assertFalse(r['training_authorized'])
    def test_complete_counts_do_not_prove_history_or_location(self):
        r=self.checker()(self.fixture())
        self.assertEqual(r['status'],'audited_with_evidence_gaps')
        self.assertIn('historical_label_availability_unproven',r['blockers'])
        self.assertIn('independent_linkage_truth_missing',r['blockers'])
        self.assertEqual(r['included_rows'],80);self.assertFalse(r['training_authorized'])
    def test_unknown_clusters_preserved_and_target_inference_qualified(self):
        a=self.fixture();a['by_split']['monthly/test'].update(cluster_missing=1)
        r=self.checker()(a)
        self.assertEqual(r['missing_cluster_rows'],1)
        self.assertFalse(r['targets']['monthly']['full_test_cluster_ci_eligible'])
        self.assertEqual(r['targets']['monthly']['test_rows'],10)
    def test_partial_and_inconsistent_audit_rejected(self):
        check=self.checker()
        for field,value in [('lineage_months',47),('included_rows',81),('original_fields_equal',False),('stop_state_unchanged',False),('model_training_executed',True)]:
            a=self.fixture();a[field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):check(a)
        a=self.fixture();del a['by_split']['jeonse/test']
        with self.assertRaises(ValueError):check(a)
    def test_invalid_count_types_and_denominators_rejected(self):
        check=self.checker()
        for value in [True,-1,1.5,float('inf'),'10']:
            a=self.fixture();a['by_split']['monthly/test']['n']=value
            with self.subTest(value=value),self.assertRaises(ValueError):check(a)
        for values in [dict(cluster_missing=11),dict(clusters=11),dict(cluster_missing=9,clusters=2)]:
            a=self.fixture();a['by_split']['monthly/test'].update(values)
            with self.assertRaises(ValueError):check(a)
    def test_input_not_modified_and_empty_target_not_approved(self):
        check=self.checker();a=self.fixture();before=copy.deepcopy(a);check(a);self.assertEqual(a,before)
        a['by_split']['monthly/test'].update(n=0,clusters=0);a['included_rows']=70;a['lineage_rows']=70
        r=check(a);self.assertIn('monthly/test_empty',r['blockers'])
    def test_join_missingness_uses_same_rows_and_historical_cutoff(self):
        import pandas as pd
        module=importlib.import_module('rentlab.research_readiness')
        self.assertTrue(callable(getattr(module,'inspect_join',None)),'학습 없이 분할별 실제 결합 검사 필요')
        data=pd.DataFrame(dict(source_row_id=['a','b','c'],cluster_id=['x','x','y'],
            date=['2023-01-01','2025-01-01','2025-01-01'],region=['r']*3,rent=[0,10,10]))
        obs=pd.DataFrame([dict(entity_key='x',feature='households',value=3,valid_from='2020-01-01',valid_to='',published_at='2024-01-01T00:00:00+09:00',source_id='s',record_id='1')])
        r=module.inspect_join(data,obs)
        self.assertEqual(r['features']['households']['jeonse/train'],dict(n=1,matched=0,missing=1))
        self.assertEqual(r['features']['households']['monthly/test'],dict(n=2,matched=1,missing=1))
        self.assertFalse(r['historical_availability_proven']);self.assertFalse(r['training_started'])
    def test_join_rejects_outside_protocol_and_invalid_target(self):
        import pandas as pd
        module=importlib.import_module('rentlab.research_readiness')
        self.assertTrue(callable(getattr(module,'inspect_join',None)))
        obs=pd.DataFrame([dict(entity_key='x',feature='households',value=3,valid_from='2020-01-01',valid_to='',published_at='2020-01-01T00:00:00+09:00',source_id='s',record_id='1')])
        for day,rent in [('2021-01-01',0),('2025-01-01',-1),('2025-01-01',float('nan'))]:
            data=pd.DataFrame(dict(source_row_id=['a'],cluster_id=['x'],date=[day],region=['r'],rent=[rent]))
            with self.assertRaises(ValueError):module.inspect_join(data,obs)
    def test_join_rejects_complex_rent_as_controlled_value_error(self):
        import pandas as pd
        module=importlib.import_module('rentlab.research_readiness')
        data=pd.DataFrame(dict(source_row_id=['a'],cluster_id=['x'],date=['2025-01-01'],region=['r'],rent=[1+2j]))
        with self.assertRaises(ValueError):module.inspect_join(data,pd.DataFrame())
    def test_join_rejects_mixed_timezones_as_controlled_value_error(self):
        import pandas as pd
        module=importlib.import_module('rentlab.research_readiness')
        data=pd.DataFrame(dict(source_row_id=['a','b'],cluster_id=['x','x'],region=['r','r'],rent=[0,0],
            date=['2025-01-01T00:00:00+09:00','2025-01-01T00:00:00+08:00']))
        with self.assertRaises(ValueError):module.inspect_join(data,pd.DataFrame())
    def test_join_rejects_timestamp_rent_before_numeric_conversion(self):
        import pandas as pd
        import numpy as np
        from datetime import datetime,date
        module=importlib.import_module('rentlab.research_readiness')
        obs=pd.DataFrame([dict(entity_key='x',feature='households',value=3,valid_from='2020-01-01',valid_to='',published_at='2020-01-01T00:00:00+09:00',source_id='s',record_id='1')])
        for value in [pd.Timestamp('2025-01-01'),datetime(2025,1,1),date(2025,1,1),np.datetime64('2025-01-01')]:
            data=pd.DataFrame(dict(source_row_id=['a'],cluster_id=['x'],date=['2023-01-01'],region=['r'],rent=[value]))
            with self.subTest(value=value),self.assertRaises(ValueError):module.inspect_join(data,obs)
    def test_join_rejects_timedelta_rent_before_numeric_conversion(self):
        import pandas as pd
        import numpy as np
        from datetime import timedelta
        module=importlib.import_module('rentlab.research_readiness')
        obs=pd.DataFrame([dict(entity_key='x',feature='households',value=3,valid_from='2020-01-01',valid_to='',published_at='2020-01-01T00:00:00+09:00',source_id='s',record_id='1')])
        for value in [pd.Timedelta(days=1),timedelta(days=1),np.timedelta64(1,'D')]:
            data=pd.DataFrame(dict(source_row_id=['a'],cluster_id=['x'],date=['2023-01-01'],region=['r'],rent=[value]))
            with self.subTest(value=value),self.assertRaises(ValueError):module.inspect_join(data,obs)
