import unittest
from bandlab.plan import candidates,fit_jobs,FAMILIES

class EarlyTimingCoverage(unittest.TestCase):
    def test_first_quarter_observes_all_families_before_moving_to_next_quarter(self):
        jobs=fit_jobs();initial=jobs[:17]
        self.assertEqual({j['family'] for j in initial},set(FAMILIES))
        self.assertEqual({j['candidate'] for j in initial},{c['id'] for c in candidates()})
        self.assertTrue(all(j['year']==2020 and j['quarter']==1 for j in initial))
        self.assertEqual({j['id'] for j in jobs[:272]},
            {f"{c['id']}_{y}Q{q}" for c in candidates() for y in range(2020,2024) for q in range(1,5)})

if __name__=='__main__':unittest.main()
