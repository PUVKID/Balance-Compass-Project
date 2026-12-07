import unittest
import numpy as np
from bandlab.metrics import calibrated_widths,portfolio_metrics

class IndependentBoundaryRegressions(unittest.TestCase):
    def test_unsigned_dates_are_checked_without_subtraction_underflow(self):
        with self.assertRaises(ValueError):
            calibrated_widths(np.array([103,102,104],dtype='uint64'),np.ones((3,1)),np.zeros((3,1)),np.ones((3,1)),[104],window=1,alpha=.5)
    def test_sigma_floor_applies_to_pool_and_target(self):
        got=calibrated_widths(np.arange(100,104),np.ones((4,1)),np.zeros((4,1)),np.array([[1e-8],[1e-8],[.0001],[.0001]]),[103],window=2,alpha=.5)
        self.assertEqual(got.tolist(),[[1.]])
    def test_gross_nan_or_wrong_shape_is_rejected(self):
        for gross in ([float('nan')],[0.,0.]):
            with self.subTest(gross=gross),self.assertRaises(ValueError):
                portfolio_metrics(dict(net_returns=[0.],gross_returns=gross,wealth=[1.],fees=[0.],turnover=[0.],trades=[]),[0.])

if __name__=='__main__':unittest.main()
