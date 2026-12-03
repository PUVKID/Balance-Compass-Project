import unittest,tempfile,json
from pathlib import Path
import numpy as np
from financelab.evaluation_store import load_completed,save_completed
from financelab.evaluation import conditional_intervals
from financelab.portfolio import simulate
from financelab.engine import publish_pending_results

class EvaluationStoreTests(unittest.TestCase):
 def test_stopped_evaluation_cannot_publish_completion(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder)
   with self.assertRaises(ValueError):publish_pending_results(root,{'status':'fixture'},lambda:False)
   self.assertFalse((root/'summary.json').exists());self.assertFalse((root/'progress.json').exists())
   checks=iter([True,False])
   with self.assertRaises(ValueError):publish_pending_results(root,{'status':'fixture'},lambda:next(checks))
   self.assertFalse((root/'progress.json').exists())
 def test_changed_finite_summary_refused(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);save_completed(root,'ridge',{}, {'fixture':np.array([1.])},{'mae':.1})
   path=root/'ridge_evaluation'/'receipt.json';receipt=json.loads(path.read_text())
   receipt['summary']['mae']=999.;path.write_text(json.dumps(receipt),encoding='utf8')
   with self.assertRaises(ValueError):load_completed(root,'ridge',{})
 def test_completed_evaluation_reuse_and_corruption_refusal(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);contract={'run':'fixture'};summary={'mae':.1}
   self.assertIsNone(load_completed(root,'ridge',contract))
   save_completed(root,'ridge',contract,{'fixture':np.array([1.])},summary)
   self.assertEqual(load_completed(root,'ridge',contract),summary)
   with self.assertRaises(ValueError):load_completed(root,'ridge',{'run':'different'})
   (root/'ridge_evaluation'/'arrays.npz').write_bytes(b'broken')
   with self.assertRaises(ValueError):load_completed(root,'ridge',contract)
 def test_partial_evaluation_not_automatically_recomputed(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);(root/'ridge_evaluation.tmp.interrupted').mkdir()
   with self.assertRaises(ValueError):load_completed(root,'ridge',{})
 def test_user_stop_blocks_accounting_and_bootstrap(self):
  with self.assertRaises(RuntimeError):simulate(np.zeros((2,1)),np.zeros(2),np.ones((2,1)),control=lambda:False)
  with self.assertRaises(RuntimeError):conditional_intervals([0.,0.],[0.,0.],[0.,0.],[.9,.9],repetitions=2,control=lambda:False)

if __name__=='__main__':unittest.main()
