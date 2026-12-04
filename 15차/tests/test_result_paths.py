import unittest
import numpy as np
from financelab.result_paths import interval_paths

class ResultPathTests(unittest.TestCase):
 def test_future_errors_do_not_enter_current_interval(self):
  caldates=np.arange(10,30);cal=np.ones((20,2))
  targets=np.arange(30,35);pred=np.zeros((5,2));sigma=np.ones((5,2))
  y=np.ones((40,2));a=interval_paths(caldates,cal,targets,pred,sigma,y)
  changed=y.copy();changed[31:]=10000
  b=interval_paths(caldates,cal,targets,pred,sigma,changed)
  self.assertEqual(a['q'][0],b['q'][0]);self.assertEqual(a['q'][1],b['q'][1])
  self.assertTrue((a['q']==1).all())
 def test_duplicate_or_overlapping_dates_refused(self):
  with self.assertRaises(ValueError):interval_paths(np.arange(10,30),np.ones((20,2)),np.array([29,30]),np.zeros((2,2)),np.ones((2,2)),np.ones((40,2)))

if __name__=='__main__':unittest.main()
