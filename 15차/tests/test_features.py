import unittest
import numpy as np
from financelab.features import features_at, training_targets, matured_residual_targets

class FeaturesTests(unittest.TestCase):
    def setUp(self):
        self.r = np.arange(200*3, dtype=float).reshape(200,3)/100000
        self.rf = np.arange(200, dtype=float)/1000000

    def test_future_changes_do_not_change_features(self):
        expected = features_at(self.r, self.rf, 80)
        changed = self.r.copy(); changed[81:] = -.5
        rf = self.rf.copy(); rf[81:] = .7
        np.testing.assert_array_equal(features_at(changed,rf,80),expected)

    def test_hand_windows_and_onehot(self):
        x = features_at(self.r,self.rf,80)
        self.assertEqual(x.shape,(3,15))
        self.assertEqual(x[1,0],self.r[80,1])
        self.assertEqual(x[1,1],self.r[79,1])
        self.assertAlmostEqual(x[1,2],self.r[76:81,1].mean())
        self.assertAlmostEqual(x[1,5],self.r[60:81,1].std(ddof=1))
        self.assertAlmostEqual(x[1,7],np.prod(1+self.r[76:81,1])-1)
        self.assertEqual(x[1,11],self.rf[80])
        np.testing.assert_array_equal(x[:,12:],np.eye(3))

    def test_fit_boundary_purges_two_unavailable_targets(self):
        np.testing.assert_array_equal(training_targets(100,90),np.arange(90,99))
        self.assertNotIn(99,training_targets(100,90))
        np.testing.assert_array_equal(matured_residual_targets(np.arange(100),80,5),np.arange(76,81))

    def test_invalid_and_warmup(self):
        for i in (61,-1,200):
            with self.assertRaises(ValueError): features_at(self.r,self.rf,i)
        bad=self.r.copy(); bad[80,1]=np.nan
        with self.assertRaises(ValueError): features_at(bad,self.rf,80)

    def test_noninteger_time_boundaries_fail_closed(self):
        for bad in (float('inf'),80.5,True,-1):
            with self.assertRaises(ValueError):matured_residual_targets(np.arange(100),bad)
            with self.assertRaises(ValueError):training_targets(bad,64)
        for bad in (1.5,True,0):
            with self.assertRaises(ValueError):matured_residual_targets(np.arange(100),80,bad)

if __name__=='__main__': unittest.main()
