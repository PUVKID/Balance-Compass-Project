import unittest,tempfile,json,hashlib
from pathlib import Path
from financelab.execution_gate import validate_gate,read_control,assert_resume_identity

class GateTests(unittest.TestCase):
 def test_resume_requires_original_entire_gate_fingerprint(self):
  original={'run_id':'fixture','approved_gate_sha256':'original-runtime-and-permissions'}
  assert_resume_identity(original,'fixture','original-runtime-and-permissions')
  with self.assertRaises(ValueError):assert_resume_identity(original,'fixture','changed-runtime')
  with self.assertRaises(ValueError):assert_resume_identity(original,'different','original-runtime-and-permissions')
 def test_no_approval_no_execution(self):
  with tempfile.TemporaryDirectory() as folder:
   with self.assertRaises(ValueError):validate_gate({},Path(folder))
 def test_modified_source_blocks(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);(root/'code.py').write_text('before',encoding='utf8')
   gate={'status':'approved_for_one_run','user_execution_authorized':True,'stability_exception_for_round15':True,
         'fit_budget':188,'files':{'code.py':hashlib.sha256(b'before').hexdigest()}}
   validate_gate(gate,root)
   (root/'code.py').write_text('after',encoding='utf8')
   with self.assertRaises(ValueError):validate_gate(gate,root)
 def test_pause_stop_and_intent_fail_closed(self):
  with tempfile.TemporaryDirectory() as folder:
   p=Path(folder)/'control.json'
   for state in ({'status':'paused'},{'status':'running','targets':[1]}, {'status':'running','intent':'stop'},{}):
    p.write_text(json.dumps(state),encoding='utf8');self.assertFalse(read_control(p))
   p.write_text('{bad',encoding='utf8');self.assertFalse(read_control(p))
   p.write_text('{"status":"running","targets":[],"intent":null}',encoding='utf8');self.assertTrue(read_control(p))

if __name__=='__main__':unittest.main()
