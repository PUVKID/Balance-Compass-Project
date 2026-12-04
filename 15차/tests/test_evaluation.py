import unittest
import numpy as np
from financelab.evaluation import conformal_radius, primary_effects, circular_block_indices

class EvaluationTests(unittest.TestCase):
 def test_finite_sample_rank_and_maturity(self):
  # target date 9 is unavailable at origin 8 and cannot inflate radius.
  dates=np.arange(10); residuals=np.arange(10,dtype=float)[:,None]
  self.assertEqual(conformal_radius(dates,residuals,8,window=5,alpha=.2),8.)
  with self.assertRaises(ValueError):conformal_radius(dates,residuals,0,alpha=.1)
 def test_primary_effects_hand_calculation(self):
  effects=primary_effects(np.array([.1,-.1]),np.array([0.,-.2]),np.array([0.,-.05]),np.array([1.,.8]))
  np.testing.assert_allclose(effects,[.1,.05,0.],atol=1e-16)
 def test_circular_blocks_are_joint_date_indices(self):
  a=circular_block_indices(7,3,np.random.default_rng(42))
  b=circular_block_indices(7,3,np.random.default_rng(42))
  np.testing.assert_array_equal(a,b);self.assertEqual(len(a),7)
  self.assertTrue(((a>=0)&(a<7)).all())
  self.assertEqual((a[1]-a[0])%7,1);self.assertEqual((a[2]-a[1])%7,1)
 def test_invalid_effect_panel_refused(self):
  with self.assertRaises(ValueError):primary_effects([0.],[0.,0.],[0.],[.9])

if __name__=='__main__':unittest.main()
