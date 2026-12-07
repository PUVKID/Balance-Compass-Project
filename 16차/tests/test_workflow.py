import unittest
import numpy as np
from bandlab.workflow import select_candidates, resolve_job, quarter_targets, training_indices
from bandlab.plan import candidates,fit_jobs

class SelectionAndMaturity(unittest.TestCase):
    def test_selection_ignores_unmatured_last_development_label(self):
        catalog=candidates();dates=np.array([100,101,102]);truth=np.zeros((3,2))
        forecasts={c['id']:np.zeros((3,2)) for c in catalog}
        for c in catalog:
            forecasts[c['id']][-1]=999. if c['id']=='ridge_1' else 0.
        result=select_candidates(catalog,dates,truth,forecasts,first_calibration_target=103)
        self.assertEqual(result['selected']['ridge'],'ridge_1')
        self.assertEqual(result['max_selection_target'],101)
        self.assertNotEqual(result['primary_family'],'mean')

    def test_every_postdevelopment_job_resolves_to_declared_selected_candidate(self):
        selected={f:next(c['id'] for c in candidates() if c['family']==f) for f in ('mean','ridge','elastic','hgb','rf','extra','mlp')}
        selection=dict(selected=selected,primary_family='ridge')
        resolved=[resolve_job(j,selection) for j in fit_jobs()]
        self.assertEqual(len(resolved),514)
        self.assertEqual(sum(j['candidate']['family']=='ridge' and j['series'].startswith('feature_') for j in resolved),55)
        self.assertTrue(all(isinstance(j['candidate'],dict) for j in resolved))
        with self.assertRaises(ValueError):resolve_job(fit_jobs()[-1],dict(selected=dict(selected,rf='ridge_1'),primary_family='mean'))

    def test_absolute_quarter_and_training_cutoff_rolling_dates(self):
        dates=np.array(['20231228','20231229','20240102','20240103','20240401'])
        np.testing.assert_array_equal(quarter_targets(dates,2024,1),[2,3])
        np.testing.assert_array_equal(training_indices(100,64,None),np.arange(64,99))
        np.testing.assert_array_equal(training_indices(100,64,5),np.arange(94,99))
        with self.assertRaises(ValueError):training_indices(65,64,None)

if __name__=='__main__':unittest.main()
