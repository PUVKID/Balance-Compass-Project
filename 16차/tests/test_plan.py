import unittest
from bandlab.plan import candidates, fit_jobs, feature_indices, evaluation_cells

class FrozenMatrix(unittest.TestCase):
    def test_candidate_and_fit_budgets_are_explicit(self):
        self.assertEqual(len(candidates()),17)
        self.assertEqual(len({x['id'] for x in candidates()}),17)
        jobs=fit_jobs()
        self.assertEqual(len(jobs),514)
        self.assertEqual(len({x['id'] for x in jobs}),514)
        self.assertEqual(sum(x['phase']=='development' for x in jobs),272)
        self.assertEqual(sum(x['phase']=='calibration' for x in jobs),176)
        self.assertEqual(sum(x['phase']=='test' for x in jobs),66)

    def test_feature_ablation_has_actual_source_indices(self):
        sets=feature_indices()
        self.assertEqual([len(sets[x]) for x in ['full','no_industry','no_common','no_volatility','no_rolling','lag_industry']], [61,12,58,59,54,51])
        self.assertNotIn(5,sets['no_volatility']);self.assertNotIn(6,sets['no_volatility'])
        self.assertIn(7,sets['no_volatility'])
        self.assertEqual(sets['lag_industry'],[0,1]+list(range(12,61)))

    def test_evaluation_cartesian_cells_and_maturation_periods(self):
        cells=evaluation_cells()
        # base7*3 periods + auxiliary3*2 periods + variants15*1 period, each135.
        self.assertEqual(len(cells),(21+6+15)*9*5*3)
        self.assertEqual(len({x['id'] for x in cells}),len(cells))
        self.assertFalse(any(x['group']=='variant' and x['period']!='test' for x in cells))
        self.assertTrue(all(x['lambda_source']=='base_family_development' for x in cells))

if __name__=='__main__':unittest.main()
