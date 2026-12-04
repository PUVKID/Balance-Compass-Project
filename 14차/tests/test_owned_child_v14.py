"""Short owned Python processes only; no research training."""
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from rentlab.owned_child import run_owned_child

class OwnedChildTests(unittest.TestCase):
    def test_log_marker_collision_and_noninline_startup_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            commands=[([sys._base_executable,'-I','-B','-X','utf8','-c','pass'],p/'same',p/'same'),
                ([sys._base_executable,'-B','-m','owned_probe','-c','pass'],p/'log',p/'start'),
                ([sys._base_executable,'-c','pass'],p/'log',p/'start')]
            for command,log,marker in commands:
                with self.subTest(command=command,marker=marker),self.assertRaises(ValueError):
                    run_owned_child(command,cwd=p,env=os.environ.copy(),log=log,marker=marker,
                        should_stop=lambda:False)
                self.assertEqual(list(p.iterdir()),[])

    def test_surviving_descendant_is_terminated_on_job_close(self):
        import ctypes
        from ctypes import wintypes as w
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);pidfile=p/'descendant.pid'
            code=("import subprocess,sys,pathlib;child=subprocess.Popen([sys.executable,'-I','-c',"
                "'import time;time.sleep(20)']);"
                f"pathlib.Path({str(pidfile)!r}).write_text(str(child.pid))")
            result=run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c',code],cwd=p,
                env=os.environ.copy(),log=p/'log',marker=p/'start',should_stop=lambda:False,poll_seconds=.02)
            self.assertEqual(result['returncode'],0)
            api=ctypes.WinDLL('kernel32',use_last_error=True)
            api.OpenProcess.argtypes=[w.DWORD,w.BOOL,w.DWORD];api.OpenProcess.restype=w.HANDLE
            api.WaitForSingleObject.argtypes=[w.HANDLE,w.DWORD];api.WaitForSingleObject.restype=w.DWORD
            api.CloseHandle.argtypes=[w.HANDLE];api.CloseHandle.restype=w.BOOL
            handle=api.OpenProcess(0x100000,False,int(pidfile.read_text()))
            if handle:
                try:self.assertEqual(api.WaitForSingleObject(handle,2000),0)
                finally:api.CloseHandle(handle)

    def test_assignment_failure_never_releases_payload(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            with patch('rentlab.owned_child._WindowsJob.assign',side_effect=OSError('controlled assignment failure')):
                with self.assertRaisesRegex(OSError,'assignment failure'):
                    run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c',"raise RuntimeError('payload ran')"],
                        cwd=p,env=os.environ.copy(),log=p/'log',marker=p/'start',should_stop=lambda:False)
            self.assertFalse((p/'start').exists())
            self.assertNotIn(b'payload ran',(p/'log').read_bytes())

    def test_exit_code_and_utf8_bytes_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            result=run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c',
                "import sys;print('한글');sys.exit(7)"],cwd=p,env=os.environ.copy(),
                log=p/'child.log',marker=p/'start',should_stop=lambda:False,poll_seconds=.02)
            self.assertEqual(result['returncode'],7)
            self.assertFalse(result['stopped'])
            self.assertIn('한글',(p/'child.log').read_text(encoding='utf8'))

    def test_explicit_stop_terminates_owned_process(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);start=time.monotonic()
            result=run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c','import time;time.sleep(20)'],
                cwd=p,env=os.environ.copy(),log=p/'child.log',marker=p/'start',
                should_stop=lambda:time.monotonic()-start>.25,poll_seconds=.02)
            self.assertTrue(result['stopped'])
            self.assertNotEqual(result['returncode'],0)
            self.assertLess(time.monotonic()-start,8)

    def test_stop_before_launch_creates_no_log_or_marker(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            with self.assertRaises(KeyboardInterrupt):
                run_owned_child([sys._base_executable,'-I','-B','-X','utf8','-c','pass'],cwd=p,env=os.environ.copy(),
                    log=p/'child.log',marker=p/'start',should_stop=lambda:True)
            self.assertEqual(list(p.iterdir()),[])

if __name__=='__main__':unittest.main()
