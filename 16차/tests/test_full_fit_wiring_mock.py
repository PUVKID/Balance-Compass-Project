import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
from bandlab import engine
from bandlab.plan import candidates,fit_jobs,FAMILIES

class DummyPredictor:
    def predict(self,X):return np.zeros(len(X))

class CompleteWiringWithoutFits(unittest.TestCase):
    def selection(self):
        return dict(selected={f:next(c['id'] for c in candidates() if c['family']==f) for f in FAMILIES},primary_family='ridge')
    def material(self,*args):
        return dict(X=np.zeros((2,61)),y=np.zeros(2),predict_X=np.zeros((49,61)),
            target_indices=np.array([100]),sigma=np.full((1,49),.0001),train_first=64,train_last=98)
    def test_all_514_hook_calls_and_selection_boundary_are_wired_without_real_fit(self):
        calls=[];publications=[]
        def fake_fit(store,bound,candidate,seed,X,y,counters,control):
            calls.append(bound['job']);counters['new_fits']+=1
            return DummyPredictor(),[]
        def selection_after_development(*args):
            self.assertEqual(len(calls),272);return self.selection()
        with tempfile.TemporaryDirectory() as directory,patch.object(engine,'materialize_job',side_effect=self.material),\
                patch.object(engine,'fit_checkpointed',side_effect=fake_fit),\
                patch.object(engine,'_selection',side_effect=selection_after_development) as selector,\
                patch.object(engine,'atomic_json',side_effect=lambda p,v:publications.append((Path(p).name,v))),\
                patch.object(engine,'_save_packet') as save:
            collected,selection,counters=engine.run_predictions(np.full(200,'20200102'),np.zeros((200,49)),np.zeros(200),None,64,Path(directory),{'mock_only':True},lambda:True)
            self.assertEqual(counters,dict(new_fits=514,reused_fits=0))
            self.assertEqual(len(calls),514);self.assertEqual(save.call_count,514);self.assertEqual(selector.call_count,1)
            self.assertEqual(sum(j['phase']=='development' for j in calls),272)
            self.assertEqual(sum(j['phase']=='calibration' for j in calls),176)
            self.assertEqual(sum(j['phase']=='test' for j in calls),66)
            self.assertEqual(publications[-1][1]['status'],'fits_complete_evaluation_pending')
            self.assertFalse(publications[-1][1]['research_complete'])

    def test_stop_during_predict_prevents_forecast_and_final_publication(self):
        running=[True]
        class StopPredictor:
            def predict(self,X):running[0]=False;return np.zeros(len(X))
        def fake_fit(store,bound,candidate,seed,X,y,counters,control):
            counters['new_fits']+=1;return StopPredictor(),[]
        with tempfile.TemporaryDirectory() as directory,patch.object(engine,'fit_jobs',return_value=fit_jobs()[:1]),\
                patch.object(engine,'materialize_job',side_effect=self.material),\
                patch.object(engine,'fit_checkpointed',side_effect=fake_fit),patch.object(engine,'_save_packet') as save,\
                patch.object(engine,'atomic_json') as publish:
            with self.assertRaisesRegex(RuntimeError,'forecast publication'):
                engine.run_predictions(np.full(200,'20200102'),np.zeros((200,49)),np.zeros(200),None,64,Path(directory),{'mock_only':True},lambda:running[0])
            self.assertEqual(save.call_count,0)
            self.assertFalse(any(call.args[1].get('status')=='fits_complete_evaluation_pending' for call in publish.call_args_list))

if __name__=='__main__':unittest.main()
