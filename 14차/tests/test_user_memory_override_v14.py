import unittest
from rentlab.frozen_execution import check_resources

class UserMemoryOverrideTests(unittest.TestCase):
    def policy(self,**extra):
        return dict(cpu_threads=2,project_model_concurrency=1,min_available_memory_bytes=16*1024**3,min_free_disk_bytes=20*1024**3,**extra)
    def test_explicit_user_memory_waiver_allows_low_memory(self):
        check_resources(self.policy(memory_start_threshold_waived_by_user=True),available_memory_bytes=1,free_disk_bytes=20*1024**3)
    def test_default_low_memory_still_refused(self):
        with self.assertRaises(ValueError):check_resources(self.policy(),available_memory_bytes=1,free_disk_bytes=20*1024**3)
    def test_waiver_does_not_waive_disk_or_invalid_observation(self):
        p=self.policy(memory_start_threshold_waived_by_user=True)
        for memory,disk in [(1,1),(-1,20*1024**3),(True,20*1024**3)]:
            with self.subTest(memory=memory,disk=disk),self.assertRaises(ValueError):check_resources(p,available_memory_bytes=memory,free_disk_bytes=disk)
    def test_waiver_requires_real_boolean(self):
        for value in ['yes',1,None]:
            with self.subTest(value=value),self.assertRaises(ValueError):check_resources(self.policy(memory_start_threshold_waived_by_user=value),available_memory_bytes=32*1024**3,free_disk_bytes=20*1024**3)
