import unittest
import numpy as np
from financelab.protocol import quarter_plan, selection_mask, allocation

class ProtocolTests(unittest.TestCase):
 def test_budget_is_fixed_before_results(self):
  plan=quarter_plan()
  self.assertEqual(len(plan),64)
  self.assertEqual(sum(len(p['candidates']) for p in plan),188)
  self.assertEqual([sum(p['stage']==s for p in plan) for s in ('validation','calibration','test')],[20,20,24])
 def test_selection_must_mature_at_first_calibration_origin(self):
  np.testing.assert_array_equal(selection_mask(np.array([98,99]),100),[True,False])
 def test_allocation_is_long_only_without_float_excess(self):
  for n in (1,3,49):
   for mode in ('ai','penalized','risk_only','equal'):
    w=allocation(np.arange(n)*.0002,np.full(n,.01),2.,mode)
    self.assertTrue((w>=0).all());self.assertLessEqual(sum(map(float,w)),1.+1e-15)
    import math
    self.assertLessEqual(math.fsum(map(float,w)),1.)
    self.assertGreater(math.fsum(map(float,w)),.99999999999999)
 def test_bad_allocation_input_refused(self):
  with self.assertRaises(ValueError):allocation([np.nan],[.01],2.,'ai')

if __name__=='__main__':unittest.main()
