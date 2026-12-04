"""Resource refusal and actual loaded native threadpool controls; no model fit."""
from pathlib import Path
import tempfile
import unittest
from threadpoolctl import threadpool_limits
from rentlab.execution_environment import resource_snapshot, checked_threadpools

class EnvironmentTests(unittest.TestCase):
    def test_actual_resource_observations_are_positive(self):
        with tempfile.TemporaryDirectory() as folder:
            d=resource_snapshot(Path(folder))
            self.assertGreater(d['available_memory_bytes'],0)
            self.assertGreaterEqual(d['total_memory_bytes'],d['available_memory_bytes'])
            self.assertGreater(d['free_disk_bytes'],0)
            self.assertIn('observed_at',d)

    def test_loaded_pools_actually_limited(self):
        import sklearn
        with threadpool_limits(limits=2):
            pools=checked_threadpools()
            self.assertTrue(pools)
            self.assertTrue(all(1<=p['num_threads']<=2 for p in pools))

    def test_absent_invalid_and_excess_pools_rejected(self):
        for pools in ([],[{'num_threads':3}],[{'num_threads':True}],[{'num_threads':0}],
                      [{'num_threads':2.0}],[{}]):
            with self.subTest(pools=pools),self.assertRaises(ValueError):
                checked_threadpools(lambda:pools)
        self.assertEqual(checked_threadpools(lambda:[{'num_threads':2}]),[{'num_threads':2}])

if __name__=='__main__':unittest.main()
