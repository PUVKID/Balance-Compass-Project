"""State access failures must be bounded, fresh, and fail closed; no training."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from rentlab.frozen_runner import _read_state
from rentlab.runtime import save_owned_state

class StateReadRetryTests(unittest.TestCase):
    def test_transient_denial_reads_fresh_stop(self):
        with patch.object(Path, 'read_text', side_effect=[PermissionError(13,'busy'), '{"run_id":"x","status":"stopped_by_user"}']) as read:
            state=_read_state('unused')
        self.assertEqual(state['status'],'stopped_by_user')
        self.assertEqual(read.call_count,2)

    def test_persistent_denial_is_bounded_and_propagated(self):
        error=PermissionError(13,'persistent')
        with patch.object(Path,'read_text',side_effect=error) as read:
            with self.assertRaises(PermissionError) as got:_read_state('unused')
        self.assertIs(got.exception,error)
        self.assertEqual(read.call_count,6)

    def test_invalid_or_missing_state_not_retried(self):
        for error in (FileNotFoundError('absent'), json.JSONDecodeError('broken','x',0)):
            with self.subTest(error=type(error).__name__), patch.object(Path,'read_text',side_effect=error) as read:
                with self.assertRaises(type(error)):_read_state('unused')
                self.assertEqual(read.call_count,1)
        with patch.object(Path,'read_text',return_value='[]'):
            with self.assertRaises(ValueError):_read_state('unused')

    def test_owned_writer_preserves_stop_and_other_owner_after_denial(self):
        for previous in ({'run_id':'x','status':'stopped_by_user'},{'run_id':'other','status':'running'}):
            with self.subTest(previous=previous), tempfile.TemporaryDirectory() as folder:
                p=Path(folder)/'state.json';p.write_text(json.dumps(previous),encoding='utf8')
                before=p.read_bytes()
                with patch.object(Path,'read_text',side_effect=[PermissionError(13,'busy'),json.dumps(previous)]):
                    self.assertFalse(save_owned_state(p,{'run_id':'x','status':'running'}))
                self.assertEqual(p.read_bytes(),before)

if __name__=='__main__':unittest.main()
