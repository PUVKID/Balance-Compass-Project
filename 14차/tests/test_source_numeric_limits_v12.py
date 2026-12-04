import math,unittest
from rentlab.national_sources import number

class SourceNumericLimitsV12(unittest.TestCase):
    def test_source_float_overflow_rejected(self):
        with self.assertRaises(ValueError):number('9'*400)
    def test_normal_and_large_finite_source_numbers_preserved(self):
        self.assertEqual(number('1,234.5'),1234.5)
        self.assertEqual(number('1,234',integer=True),1234)
        self.assertTrue(math.isfinite(number('1'+'0'*308)))
        self.assertEqual(number(''),None)
