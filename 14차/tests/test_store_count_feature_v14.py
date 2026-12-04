import unittest
import pandas as pd
from rentlab.feature_store import FEATURES,validate_observations,join_features


class StoreCountFeatureTests(unittest.TestCase):
    def observation(self,value):
        return pd.DataFrame([dict(entity_key='서울특별시 종로구',feature='regional_store_count',value=value,
            valid_from='2022-01-01',valid_to='2023-01-01',published_at='2026-12-02T00:00:00+00:00',
            source_id='SBIZ_CANDIDATE',record_id='row-1')])

    def test_registered_separately_and_nonnegative_integer_domain(self):
        self.assertEqual(FEATURES.get('local_context'),['regional_store_count'])
        for value in [0,123]:
            with self.subTest(value=value):
                self.assertEqual(validate_observations(self.observation(value)).value.iloc[0],value)
        for value in [-1,1.5]:
            with self.subTest(value=value),self.assertRaises(ValueError):
                validate_observations(self.observation(value))

    def contracts(self):
        return pd.DataFrame(dict(source_row_id=['a','b','c'],date=['2022-01-02','2022-01-02','2023-01-01'],
            region=['서울특별시 종로구','서울특별시 중구','서울특별시 종로구']))

    def test_retrospective_preserves_actual_zero_missing_and_row_order(self):
        contracts=self.contracts();before=contracts.copy(deep=True)
        joined,audit=join_features(contracts,self.observation(0),'retrospective_snapshot','region')
        self.assertEqual(joined.source_row_id.tolist(),['a','b','c'])
        self.assertEqual(joined.regional_store_count.iloc[0],0)
        self.assertTrue(joined.regional_store_count.iloc[1:].isna().all())
        self.assertEqual(joined.regional_store_count__missing.tolist(),[0,1,1])
        self.assertEqual(audit['features']['regional_store_count']['matched_rows'],1)
        self.assertFalse(audit['historical_availability_proven'])
        pd.testing.assert_frame_equal(contracts,before)

    def test_strict_asof_never_uses_later_acquisition_proxy(self):
        joined,audit=join_features(self.contracts(),self.observation(123),'strict_asof','region')
        self.assertTrue(joined.regional_store_count.isna().all())
        self.assertEqual(audit['features']['regional_store_count']['matched_rows'],0)
        self.assertFalse(audit['historical_availability_proven'])
