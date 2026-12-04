import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from rentlab.runtime import atomic_json

class AtomicRetryTests(unittest.TestCase):
    def test_transient_windows_reader_lock_retried(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'state.json';p.write_text('{"old":true}',encoding='utf8')
            import os
            original=os.replace;calls=[]
            def replace(src,dst):
                calls.append(1)
                if len(calls)<3:raise PermissionError('controlled reader lock')
                return original(src,dst)
            with patch('rentlab.runtime.os.replace',side_effect=replace),patch('rentlab.runtime.time.sleep'):
                atomic_json(p,{'new':True})
            self.assertEqual(json.loads(p.read_text()),{'new':True});self.assertEqual(len(calls),3)
            self.assertEqual(len(list(Path(directory).glob('*.tmp'))),0)
    def test_persistent_permission_failure_bounded_and_old_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'state.json';p.write_text('{"old":true}',encoding='utf8')
            with patch('rentlab.runtime.os.replace',side_effect=PermissionError('persistent')) as replace,patch('rentlab.runtime.time.sleep'):
                with self.assertRaises(PermissionError):atomic_json(p,{'new':True})
            self.assertEqual(replace.call_count,6);self.assertEqual(json.loads(p.read_text()),{'old':True})
            self.assertEqual(len(list(Path(directory).glob('*.tmp'))),0)
