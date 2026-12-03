import tempfile,unittest
from unittest.mock import patch
from pathlib import Path
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.ensemble import HistGradientBoostingRegressor
from threadpoolctl import threadpool_limits
from financelab.checkpoint import fit_or_restore,ControlBlocked,guard_path
class CheckpointTests(unittest.TestCase):
 def test_reparse_point_and_escape_refused(self):
  from types import SimpleNamespace
  import stat
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);fake=root/'external_link'
   original=Path.lstat
   def attributes(path,*args,**kwargs):
    if path==fake:return SimpleNamespace(st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT,st_mode=stat.S_IFDIR)
    return original(path,*args,**kwargs)
   with patch.object(Path,'lstat',attributes):
    with self.assertRaises(ValueError):guard_path(fake,root)
   with self.assertRaises(ValueError):guard_path(root.parent/'outside',root)
 def test_hgb_real_fit_restore_skip(self):
  with tempfile.TemporaryDirectory() as folder, threadpool_limits(limits=2):
   X=np.arange(400,dtype=float).reshape(200,2)/400;y=np.sin(X[:,0]);calls=[];counts={'new_fits':0,'reused_fits':0}
   def factory():calls.append(1);return HistGradientBoostingRegressor(max_iter=3,max_leaf_nodes=3,early_stopping=False,random_state=42)
   first=fit_or_restore(Path(folder),{'toy_hgb':True},factory,X,y,counts)
   second=fit_or_restore(Path(folder),{'toy_hgb':True},factory,X,y,counts)
   np.testing.assert_array_equal(first.predict(X),second.predict(X))
   self.assertEqual(counts,{'new_fits':1,'reused_fits':1});self.assertEqual(len(calls),1)
 def test_row_order_and_contract_changes_do_not_reuse(self):
  with tempfile.TemporaryDirectory() as folder:
   X=np.array([[0.],[1.],[2.]]);y=np.array([0.,1.,2.]);counts={'new_fits':0,'reused_fits':0}
   fit_or_restore(Path(folder),{'source':'a'},lambda:Ridge(),X,y,counts)
   fit_or_restore(Path(folder),{'source':'b'},lambda:Ridge(),X,y,counts)
   fit_or_restore(Path(folder),{'source':'a'},lambda:Ridge(),X[::-1],y[::-1],counts)
   self.assertEqual(counts,{'new_fits':3,'reused_fits':0})
 def test_existing_lock_refuses_factory(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);X=np.array([[0.],[1.]]);y=np.array([0.,1.]);counts={'new_fits':0,'reused_fits':0}
   fit_or_restore(root,{},lambda:Ridge(),X,y,counts)
   key=next(root.glob('*/receipt.json')).parent.name
   lock=root/(key+'.lock');lock.write_text('other owner',encoding='utf8')
   with self.assertRaises(FileExistsError):fit_or_restore(root,{},lambda:self.fail('factory called'),X,y,counts)
   self.assertEqual(lock.read_text(encoding='utf8'),'other owner')
 def test_real_fit_restore_skip(self):
  with tempfile.TemporaryDirectory() as folder:
   X=np.array([[0.],[1.],[2.],[3.]]);y=np.array([0.,2.,4.,6.]);calls=[]
   def factory():calls.append('build');return Ridge(alpha=1.)
   counts={'new_fits':0,'reused_fits':0}
   first=fit_or_restore(Path(folder),{'alpha':1,'seed':42},factory,X,y,counts)
   second=fit_or_restore(Path(folder),{'alpha':1,'seed':42},factory,X,y,counts)
   np.testing.assert_array_equal(first.predict(X),second.predict(X))
   self.assertEqual(len(calls),1);self.assertEqual(counts,{'new_fits':1,'reused_fits':1})
 def test_changed_data_cannot_reuse(self):
  with tempfile.TemporaryDirectory() as folder:
   counts={'new_fits':0,'reused_fits':0};X=np.array([[0.],[1.]]);y=np.array([0.,1.])
   fit_or_restore(Path(folder),{},lambda:Ridge(),X,y,counts)
   fit_or_restore(Path(folder),{},lambda:Ridge(),X,y+1,counts)
   self.assertEqual(counts['new_fits'],2);self.assertEqual(counts['reused_fits'],0)
 def test_corruption_refused_no_refit(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);counts={'new_fits':0,'reused_fits':0};X=np.array([[0.],[1.]]);y=np.array([0.,1.])
   fit_or_restore(root,{},lambda:Ridge(),X,y,counts)
   next(root.glob('*/model.joblib')).write_bytes(b'broken')
   with self.assertRaises(ValueError):fit_or_restore(root,{},lambda:Ridge(),X,y,counts)
   self.assertEqual(counts['new_fits'],1)
 def test_user_stop_before_fit_or_restore(self):
  with tempfile.TemporaryDirectory() as folder:
   X=np.array([[0.],[1.]]);y=np.array([0.,1.]);counts={'new_fits':0,'reused_fits':0}
   with self.assertRaises(ControlBlocked):fit_or_restore(Path(folder),{},lambda:Ridge(),X,y,counts,control=lambda:False)
   self.assertEqual(counts['new_fits'],0)
 def test_interrupted_save_refuses_automatic_refit(self):
  with tempfile.TemporaryDirectory() as folder:
   X=np.array([[0.],[1.]]);y=np.array([0.,1.]);counts={'new_fits':0,'reused_fits':0}
   with patch('financelab.checkpoint.joblib.dump',side_effect=OSError('simulated storage interruption')):
    with self.assertRaises(OSError):fit_or_restore(Path(folder),{},lambda:Ridge(),X,y,counts)
   with self.assertRaises(ValueError):fit_or_restore(Path(folder),{},lambda:Ridge(),X,y,counts)
   self.assertEqual(counts['new_fits'],1)
 def test_stop_after_return_preserves_completed_fit(self):
  with tempfile.TemporaryDirectory() as folder:
   X=np.array([[0.],[1.]]);y=np.array([0.,1.]);counts={'new_fits':0,'reused_fits':0};checks=[]
   def control():checks.append(1);return len(checks)<4
   with self.assertRaises(ControlBlocked):fit_or_restore(Path(folder),{},lambda:Ridge(),X,y,counts,control=control)
   self.assertEqual(len(list(Path(folder).glob('*/receipt.json'))),1)
   fit_or_restore(Path(folder),{},lambda:Ridge(),X,y,counts)
   self.assertEqual(counts,{'new_fits':1,'reused_fits':1})
if __name__=='__main__':unittest.main()
