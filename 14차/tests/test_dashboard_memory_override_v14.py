import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from tests import test_dashboard_preparation_v14 as fixtures
import run_dashboard

class DashboardMemoryOverrideTests(unittest.TestCase):
    def test_user_waiver_is_visible_and_memory_does_not_block_ready(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'p.json';d=fixtures.PreparationTests().sample();d['memory_start_threshold_waived_by_user']=True;p.write_text(json.dumps(d),'utf8')
            with patch('run_dashboard.resource_snapshot',return_value=dict(available_memory_bytes=1,total_memory_bytes=64*1024**3,free_disk_bytes=20*1024**3,observed_at='now')):
                result=run_dashboard.load_status(None,preparation=p)
            self.assertTrue(result['resources']['ready'])
            self.assertTrue(result['resources']['memory_start_threshold_waived_by_user'])
    def test_invalid_waiver_does_not_become_approval(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'p.json';d=fixtures.PreparationTests().sample();d['memory_start_threshold_waived_by_user']='yes';p.write_text(json.dumps(d),'utf8')
            self.assertEqual(run_dashboard.read_preparation(p)['status'],'unavailable')
