import unittest
import numpy as np
from rentlab.engine import metrics, conformal_radius


class MetricRealValuesV11(unittest.TestCase):
    def test_metrics_rejects_complex_inputs_without_truncation(self):
        for dtype in (np.complex128, object):
            values = np.array([1 + 100j], dtype=dtype)
            for label, args in (
                ('actual', (values, [1])),
                ('predicted', ([1], values)),
                ('radius', ([1], [1], np.array(1 + 100j, dtype=dtype))),
            ):
                with self.subTest(dtype=str(dtype), argument=label):
                    with self.assertRaises(ValueError):
                        metrics(*args)

    def test_conformal_rejects_complex_residuals(self):
        for dtype in (np.complex128, object):
            with self.subTest(dtype=str(dtype)):
                with self.assertRaises(ValueError):
                    conformal_radius(np.array([1 + 100j, 2], dtype=dtype), .5)

    def test_alpha_requires_finite_real_scalar(self):
        for alpha in ([.1], [[.1]], np.array([.1]), np.array([[.1]]),
                      .1 + .2j, np.array(.1 + .2j), '0.1', None, True,
                      np.nan, np.inf, 10 ** 400):
            for label, call in (
                ('metrics', lambda: metrics([1], [1], alpha=alpha)),
                ('conformal', lambda: conformal_radius(range(10), alpha)),
            ):
                with self.subTest(alpha=repr(alpha), function=label):
                    with self.assertRaises(ValueError):
                        call()
        for alpha in (.1, np.float32(.1), np.array(.1)):
            with self.subTest(valid_alpha=repr(alpha)):
                self.assertEqual(metrics([1], [1], alpha=alpha)['mae'], 0)
                self.assertIsNotNone(conformal_radius(range(20), alpha))

    def test_conversion_errors_are_value_errors(self):
        calls = (
            lambda: metrics([10 ** 400], [1]),
            lambda: metrics([1], [10 ** 400]),
            lambda: metrics([1], [1], radius=10 ** 400),
            lambda: conformal_radius([10 ** 400]),
            lambda: metrics(['not-a-number'], [1]),
            lambda: conformal_radius(['not-a-number']),
        )
        for index, call in enumerate(calls):
            with self.subTest(case=index):
                with self.assertRaises(ValueError):
                    call()


if __name__ == '__main__':
    unittest.main()
