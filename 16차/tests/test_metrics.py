import unittest
import numpy as np
from bandlab.metrics import point_metrics, interval_metrics, calibrated_widths, primary_effects

class NumericalContracts(unittest.TestCase):
    def test_point_baseline_sign_and_zero_denominator(self):
        got=point_metrics(np.array([[1.,3.]]),np.array([[0.,1.]]),np.zeros((1,2)))
        self.assertAlmostEqual(got['mae'],1.5);self.assertAlmostEqual(got['rmse'],np.sqrt(2.5))
        self.assertAlmostEqual(got['mse_difference'], -2.5);self.assertAlmostEqual(got['r2_baseline'],.5)
        self.assertIsNone(point_metrics(np.zeros((1,2)),np.ones((1,2)),np.zeros((1,2)))['r2_baseline'])
    def test_interval_score_positive_part_not_signed_error(self):
        got=interval_metrics(np.array([[0.,3.]]),np.array([[0.,0.]]),np.ones((1,2)))
        self.assertEqual(got['coverage'],.5);self.assertEqual(got['width'],2.)
        self.assertEqual(got['interval_score'],22.)
    def test_pool_uses_matured_date_window_and_not_future_errors(self):
        dates=np.arange(100,106);truth=np.array([[1.],[2.],[3.],[4.],[999.],[999.]])
        pred=np.zeros_like(truth);sigma=np.ones_like(truth)
        # target105 has origin103: residual dates102,103, never104.
        got=calibrated_widths(dates,truth,pred,sigma,[105],window=2,alpha=.5)
        self.assertEqual(got.tolist(),[[4.]])
        with self.assertRaises(ValueError):calibrated_widths(dates,truth,pred,sigma,[101],window=2,alpha=.5)
    def test_primary_gain_and_loss_signs(self):
        out=primary_effects(np.array([-.1,.1]),np.array([-.2,.0]),np.array([.9,.9]))
        np.testing.assert_allclose(out,[.1,.1,0.],atol=1e-15)

if __name__=='__main__':unittest.main()
