"""Tiny controlled estimators only; not a real-data experiment."""
import json
from pathlib import Path
import tempfile
import unittest
import threading
from sklearn.base import BaseEstimator
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyRegressor
from rentlab.fit_telemetry import track_fits

class NoLearning(BaseEstimator):
    def fit(self,x,y=None):self.called=True;return self

class Failing(BaseEstimator):
    def fit(self,x,y=None):raise RuntimeError('controlled failure')

class TelemetryTests(unittest.TestCase):
    def test_parallel_outer_fit_is_rejected_before_estimator_call(self):
        entered=threading.Event();release=threading.Event();errors=[]
        class Blocking(BaseEstimator):
            def fit(self,x,y=None):
                entered.set()
                if not release.wait(3):raise RuntimeError('controlled timeout')
                return self
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'fits.json';second=NoLearning()
            with track_fits(p,token='controlled',expected=1,should_stop=lambda:False):
                def run():
                    try:Pipeline([('model',Blocking())]).fit([[1]],[1])
                    except BaseException as error:errors.append(error)
                worker=threading.Thread(target=run);worker.start()
                try:
                    self.assertTrue(entered.wait(2))
                    with self.assertRaisesRegex(ValueError,'parallel'):
                        Pipeline([('model',second)]).fit([[1]],[1])
                    self.assertFalse(hasattr(second,'called'))
                finally:release.set();worker.join(3)
                self.assertFalse(worker.is_alive());self.assertEqual(errors,[])
            self.assertEqual(json.loads(p.read_text())['completed'],1)

    def test_nested_estimators_count_only_outer_fit(self):
        for estimator in (DummyRegressor(),Pipeline([('model',NoLearning())])):
            with self.subTest(estimator=type(estimator).__name__), tempfile.TemporaryDirectory() as folder:
                p=Path(folder)/'fits.json';model=Pipeline([('model',estimator)])
                with track_fits(p,token='controlled',expected=1,should_stop=lambda:False):
                    self.assertIs(model.fit([[1],[2]],[1,2]),model)
                d=json.loads(p.read_text(encoding='utf8'))
                self.assertEqual((d['started'],d['completed'],len(d['events'])),(1,1,1))

    def test_outer_pipeline_and_dummy_counts_return_values_and_restores(self):
        original=Pipeline.fit;dummy_original=DummyRegressor.fit
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'fits.json';model=Pipeline([('model',NoLearning())])
            with track_fits(p,token='controlled',expected=2,should_stop=lambda:False):
                self.assertIs(model.fit([[1],[2]],[1,2]),model)
                DummyRegressor().fit([[1],[2]],[1,2])
            d=json.loads(p.read_text(encoding='utf8'))
            self.assertEqual((d['started'],d['completed'],d['expected']),(2,2,2))
            self.assertEqual(len(d['events']),2)
            self.assertTrue(all(e['seconds']>=0 for e in d['events']))
        self.assertIs(Pipeline.fit,original);self.assertIs(DummyRegressor.fit,dummy_original)

    def test_stop_before_fit_does_not_call_estimator(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'fits.json';est=NoLearning()
            with self.assertRaises(KeyboardInterrupt):
                with track_fits(p,token='controlled',expected=1,should_stop=lambda:True):
                    Pipeline([('model',est)]).fit([[1]],[1])
            self.assertFalse(hasattr(est,'called'))
            self.assertEqual(json.loads(p.read_text())['started'],0)

    def test_failure_is_preserved_and_methods_restored(self):
        original=Pipeline.fit
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'fits.json'
            with self.assertRaisesRegex(RuntimeError,'controlled failure'):
                with track_fits(p,token='controlled',expected=1,should_stop=lambda:False):
                    Pipeline([('model',Failing())]).fit([[1]],[1])
            d=json.loads(p.read_text());self.assertEqual((d['started'],d['completed']),(1,0))
            self.assertEqual(d['events'][0]['status'],'failed')
        self.assertIs(Pipeline.fit,original)

    def test_unplanned_fit_is_rejected_before_call(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'fits.json';second=NoLearning()
            with self.assertRaisesRegex(ValueError,'planned'):
                with track_fits(p,token='controlled',expected=1,should_stop=lambda:False):
                    Pipeline([('model',NoLearning())]).fit([[1]],[1])
                    Pipeline([('model',second)]).fit([[1]],[1])
            self.assertFalse(hasattr(second,'called'))
            self.assertEqual(json.loads(p.read_text())['completed'],1)

    def test_incomplete_count_and_thread_check_reject(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'fits.json'
            with self.assertRaisesRegex(ValueError,'incomplete'):
                with track_fits(p,token='controlled',expected=1,should_stop=lambda:False):pass
            p=Path(folder)/'threads.json';est=NoLearning()
            def reject():raise ValueError('thread budget')
            with self.assertRaisesRegex(ValueError,'thread budget'):
                with track_fits(p,token='controlled',expected=1,should_stop=lambda:False,thread_check=reject):
                    Pipeline([('model',est)]).fit([[1]],[1])
            self.assertFalse(hasattr(est,'called'))

if __name__=='__main__':unittest.main()
