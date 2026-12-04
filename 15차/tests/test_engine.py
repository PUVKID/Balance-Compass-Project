import unittest,tempfile
from unittest.mock import patch
from pathlib import Path
import numpy as np
from financelab.engine import quarter_indices, validation_choice, build_feature_bank,run_predictions

class EngineTests(unittest.TestCase):
 def test_full_plan_wiring_without_actual_fit(self):
  from financelab.protocol import quarter_plan
  dates=np.array([str(np.datetime64('1989-01-01')+np.timedelta64(i,'D')).replace('-','') for i in range(64)]+['19900101','20090101']+[f'{p["year"]}{3*p["quarter"]-2:02d}02' for p in quarter_plan()])
  r=np.zeros((len(dates),2));rf=np.zeros(len(dates));calls=[]
  class FakeModel:
   def predict(self,X):return np.zeros(len(X))
  def fake_fit(store,contract,factory,X,y,counts,control):
   self.assertLessEqual(contract['train_last_target'],contract['first_prediction_target']-2)
   self.assertEqual(len(y),len(X));calls.append(contract);counts['new_fits']+=1
   return FakeModel()
  with tempfile.TemporaryDirectory() as folder,patch('financelab.checkpoint.fit_or_restore',fake_fit):
   _,chosen,primary=run_predictions(dates,r,rf,Path(folder),{'toy':True},lambda:True)
   self.assertEqual(len(calls),188);self.assertEqual(set(chosen),{'ridge','hgb'})
   self.assertTrue((Path(folder)/'predictions_complete.json').is_file())
 def test_quarters_use_observed_target_dates(self):
  dates=np.array(['20100104','20100331','20100401','20150102'])
  np.testing.assert_array_equal(quarter_indices(dates,2010,1),[0,1])
 def test_candidate_selection_excludes_unmatured_last_date(self):
  # Candidate a wins on available target98; b would win only using future99.
  rows={'ridge_001':(np.array([98,99]),np.array([[0.],[100.]])),
        'ridge_010':(np.array([98,99]),np.array([[1.],[0.]])),
        'ridge_100':(np.array([98,99]),np.array([[2.],[0.]])),
        'hgb_07':(np.array([98,99]),np.array([[3.],[0.]])),
        'hgb_15':(np.array([98,99]),np.array([[4.],[0.]]))}
  y=np.zeros((101,1))
  chosen,primary,scores=validation_choice(rows,y,100)
  self.assertEqual(chosen['ridge'],'ridge_001');self.assertEqual(primary,'ridge')
  self.assertEqual(scores['ridge_001'],0.)
 def test_feature_bank_labels_have_exact_two_day_delay(self):
  r=np.arange(100*2,dtype=float).reshape(100,2)/10000;rf=np.zeros(100)
  bank=build_feature_bank(r,rf)
  self.assertEqual(bank.shape,(36,2,14))
  np.testing.assert_array_equal(bank[0,:,0],r[62]) # bank[0] target64
  np.testing.assert_array_equal(bank[-1,:,0],r[97]) # target99

if __name__=='__main__':unittest.main()
