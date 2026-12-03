"""Exercise actual supervisor poll/final telemetry readers without real models."""
import importlib,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from rentlab.runtime import atomic_json
from rentlab.frozen_runner import _launch_step

class TelemetryReadRetryTests(unittest.TestCase):
 def test_poll_transient_denial_recovers_and_persistent_denial_fails_closed(self):
  fixture=importlib.import_module('test_frozen_runner_v14').SupervisorTests()
  original=Path.read_text
  for persistent in (False,True):
   with self.subTest(persistent=persistent),tempfile.TemporaryDirectory() as folder:
    p=Path(folder);attempts=[]
    def child(root,plan,step,output,state,should_stop,poll):
     path=output/'감독기록'/(step['name']+'_fits.json')
     atomic_json(path,{'token':state['run_id'],'completed':step['fits']})
     def read(pathself,*args,**kwargs):
      if pathself==path:
       attempts.append(1)
       if persistent or len(attempts)==1:raise PermissionError(13,'controlled telemetry denial')
      return original(pathself,*args,**kwargs)
     with patch.object(Path,'read_text',read):poll(123)
     return dict(returncode=0,stopped=False,pid=123,completed_fits=step['fits'])
    code=fixture.exercise(p,child)
    self.assertEqual(code,2 if persistent else 0)
    if persistent:self.assertEqual(len(attempts),6)

 def test_final_transient_denial_recovers_and_persistent_denial_propagates(self):
  original=Path.read_text
  for persistent in (False,True):
   with self.subTest(persistent=persistent),tempfile.TemporaryDirectory() as folder:
    root=Path(folder);(root/'감독기록').mkdir();path=root/'감독기록/primary_general_fits.json';attempts=[]
    atomic_json(path,{'token':'owned','completed':8,'expected':8,'status':'completed'})
    state={'run_id':'owned','freeze_manifest':'unused','freeze_sha256':'a'*64}
    step={'name':'primary_general','fits':8}
    def read(pathself,*args,**kwargs):
     if pathself==path:
      attempts.append(1)
      if persistent or len(attempts)==1:raise PermissionError(13,'controlled telemetry denial')
     return original(pathself,*args,**kwargs)
    with patch('rentlab.frozen_runner.run_owned_child',return_value={'returncode':0,'stopped':False,'pid':123}),patch.object(Path,'read_text',read):
     if persistent:
      with self.assertRaises(PermissionError):_launch_step(root,{'research_root':'.'},step,root,state,lambda:False,lambda pid:None)
     else:self.assertEqual(_launch_step(root,{'research_root':'.'},step,root,state,lambda:False,lambda pid:None)['completed_fits'],8)
    self.assertEqual(len(attempts),6 if persistent else 2)

if __name__=='__main__':unittest.main()
