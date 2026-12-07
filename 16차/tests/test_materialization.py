import unittest
import numpy as np
from bandlab.workflow import build_feature_cube,materialize_job

class ActualArrayClock(unittest.TestCase):
    def fixture(self):
        rng=np.random.default_rng(81);r=rng.normal(0.,.01,(200,49));rf=np.zeros(200)
        days=np.datetime64('2019-12-01')+np.arange(200).astype('timedelta64[D]')
        dates=np.char.replace(days.astype('U10'),'-','')
        return dates,r,rf
    def test_rolling_training_and_prediction_rows_have_two_date_gap(self):
        dates,r,rf=self.fixture();cube=build_feature_cube(r,rf,64)
        job=dict(year=2020,quarter=2,features='no_industry',window=5)
        m=materialize_job(job,dates,r,cube,64);first=int(m['target_indices'][0])
        self.assertEqual(m['train_last'],first-2)
        self.assertEqual(m['train_first'],first-6)
        self.assertEqual(m['X'].shape,(5*49,12))
        np.testing.assert_array_equal(m['predict_X'][:49,0],r[first-2])
        np.testing.assert_array_equal(m['y'],r[first-6:first-1].ravel())
    def test_future_price_perturbation_cannot_change_first_prediction_features_or_scale(self):
        dates,r,rf=self.fixture();cube=build_feature_cube(r,rf,64)
        job=dict(year=2020,quarter=2,features='no_volatility',window=5)
        before=materialize_job(job,dates,r,cube,64);first=int(before['target_indices'][0])
        changed=r.copy();changed[first-1:]=.5
        after=materialize_job(job,dates,changed,build_feature_cube(changed,rf,64),64)
        np.testing.assert_array_equal(before['X'],after['X'])
        np.testing.assert_array_equal(before['predict_X'][:49],after['predict_X'][:49])
        np.testing.assert_array_equal(before['sigma'][0],after['sigma'][0])
        self.assertEqual(before['predict_X'].shape[1],59)

if __name__=='__main__':unittest.main()
