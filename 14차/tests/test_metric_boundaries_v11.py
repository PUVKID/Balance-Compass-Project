import unittest
import numpy as np
from rentlab.engine import metrics, conformal_radius

class MetricBoundariesV11(unittest.TestCase):
    def test_shape_mismatch_rejected(self):
        for y,p in [([100,200],[[100],[200]]),([100,200],[100]),(100,100)]:
            with self.subTest(y=y,p=p), self.assertRaises(ValueError): metrics(y,p)
    def test_empty_and_nonfinite_rejected(self):
        for y,p in [([],[]),([100],[np.nan]),([np.inf],[100])]:
            with self.subTest(y=y,p=p), self.assertRaises(ValueError): metrics(y,p)
    def test_invalid_interval_parameters_rejected(self):
        for radius,alpha in [(-10,.1),(np.nan,.1),(np.inf,.1),([1,2],.1),(1,0),(1,1),(None,0)]:
            with self.subTest(radius=radius,alpha=alpha), self.assertRaises(ValueError): metrics([100,200],[100,200],radius,alpha)
    def test_radius_requires_vector(self):
        for values in [3,[[1,2],[3,4]]]:
            with self.subTest(values=values), self.assertRaises(ValueError): conformal_radius(values)
    def test_overflow_rejected(self):
        with self.assertRaises(ValueError): metrics([1e308],[-1e308])
    def test_valid_metrics_and_radius_unchanged(self):
        y=np.array([100.,200.,300.]);p=np.array([90.,210.,300.]);saved=y.copy()
        value=metrics(y,p,10)
        self.assertAlmostEqual(value['mae'],20/3);self.assertAlmostEqual(value['rmse'],np.sqrt(200/3))
        self.assertEqual(value['coverage'],1);self.assertEqual(value['width'],20);self.assertEqual(value['interval_score'],20)
        np.testing.assert_array_equal(y,saved)
        self.assertIsNone(conformal_radius([]));self.assertEqual(conformal_radius(range(10)),9)
