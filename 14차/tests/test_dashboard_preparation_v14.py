"""Preparation facts are independent from absent model results."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import run_dashboard

class PreparationTests(unittest.TestCase):
    def sample(self):
        return dict(status='validated_snapshot_inputs_not_model_results',raw_rows=4845086,
            eligible_rows=2857449,excluded_rows=1987637,matched_rows=2827395,missing_rows=30054,
            unknown_cluster_rows=31,strict_asof_approved_features=0,
            min_available_memory_bytes=16*1024**3,min_free_disk_bytes=20*1024**3,
            updated_at='2026-12-03T00:00:00+09:00',feature_mode='retrospective_snapshot',private_path='hidden')
    def test_preparation_facts_without_completed_result_and_no_private_fields(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'prep.json';p.write_text(json.dumps(self.sample()),encoding='utf8')
            with patch('run_dashboard.resource_snapshot',return_value=dict(available_memory_bytes=15*1024**3,total_memory_bytes=64*1024**3,free_disk_bytes=100*1024**3,observed_at='now')):
                result=run_dashboard.load_status(None,preparation=p)
            self.assertEqual(result['mode'],'UNCONNECTED')
            self.assertEqual(result['preparation']['eligible_rows'],2857449)
            self.assertNotIn('private_path',result['preparation'])
            self.assertFalse(result['resources']['ready'])
    def test_incoherent_or_invalid_preparation_is_unavailable(self):
        bad=[dict(raw_rows=1),dict(matched_rows=1),dict(missing_rows=True),dict(unknown_cluster_rows=3000000),
             dict(raw_rows=10**1000),dict(min_available_memory_bytes=1),dict(feature_mode='strict_asof')]
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'prep.json'
            for values in bad:
                p.write_text(json.dumps({**self.sample(),**values}),encoding='utf8')
                with self.subTest(values=values):self.assertEqual(run_dashboard.read_preparation(p)['status'],'unavailable')
    def test_resource_ready_requires_memory_and_disk_and_errors_are_unknown(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'prep.json';p.write_text(json.dumps(self.sample()),encoding='utf8')
            for memory,disk,ready in [(16,20,True),(15,20,False),(16,19,False)]:
                with patch('run_dashboard.resource_snapshot',return_value=dict(available_memory_bytes=memory*1024**3,total_memory_bytes=64*1024**3,free_disk_bytes=disk*1024**3,observed_at='now')):
                    self.assertEqual(run_dashboard.load_status(None,preparation=p)['resources']['ready'],ready)
            with patch('run_dashboard.resource_snapshot',side_effect=OSError('controlled')):
                self.assertEqual(run_dashboard.load_status(None,preparation=p)['resources']['status'],'unavailable')

if __name__=='__main__':unittest.main()
