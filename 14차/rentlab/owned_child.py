"""Run one isolated Python child in an owned, kill-on-close Windows job."""
import ctypes
from ctypes import wintypes as w
import os
from pathlib import Path
import subprocess
import sys
import time


class _WindowsJob:
    def __init__(self):
        if os.name!='nt':raise RuntimeError('owned execution requires Windows job objects')
        class Basic(ctypes.Structure):
            _fields_=[('process_time',ctypes.c_longlong),('job_time',ctypes.c_longlong),
                ('flags',w.DWORD),('minimum',ctypes.c_size_t),('maximum',ctypes.c_size_t),
                ('active',w.DWORD),('affinity',ctypes.c_size_t),('priority',w.DWORD),('scheduling',w.DWORD)]
        class IO(ctypes.Structure):
            _fields_=[(name,ctypes.c_ulonglong) for name in ('read_ops','write_ops','other_ops','read_bytes','write_bytes','other_bytes')]
        class Extended(ctypes.Structure):
            _fields_=[('basic',Basic),('io',IO),('process_memory',ctypes.c_size_t),
                ('job_memory',ctypes.c_size_t),('peak_process',ctypes.c_size_t),('peak_job',ctypes.c_size_t)]
        self.api=ctypes.WinDLL('kernel32',use_last_error=True)
        for name,args,result in (
            ('CreateJobObjectW',[ctypes.c_void_p,w.LPCWSTR],w.HANDLE),
            ('SetInformationJobObject',[w.HANDLE,ctypes.c_int,ctypes.c_void_p,w.DWORD],w.BOOL),
            ('AssignProcessToJobObject',[w.HANDLE,w.HANDLE],w.BOOL),
            ('TerminateJobObject',[w.HANDLE,w.UINT],w.BOOL),
            ('CloseHandle',[w.HANDLE],w.BOOL)):
            function=getattr(self.api,name);function.argtypes=args;function.restype=result
        self.handle=self.api.CreateJobObjectW(None,None)
        if not self.handle:raise ctypes.WinError(ctypes.get_last_error())
        limits=Extended();limits.basic.flags=0x2000
        if not self.api.SetInformationJobObject(self.handle,9,ctypes.byref(limits),ctypes.sizeof(limits)):
            error=ctypes.WinError(ctypes.get_last_error());self.close();raise error

    def assign(self,child):
        if not self.api.AssignProcessToJobObject(self.handle,w.HANDLE(int(child._handle))):
            raise ctypes.WinError(ctypes.get_last_error())

    def terminate(self):
        if not self.api.TerminateJobObject(self.handle,130):
            raise ctypes.WinError(ctypes.get_last_error())

    def close(self):
        if self.handle:
            self.api.CloseHandle(self.handle);self.handle=None


def run_owned_child(command, *, cwd, env, log, marker, should_stop, poll_seconds=1, on_poll=None):
    """Preserve exit/log bytes. Release payload only after job ownership succeeds.

    Only the current base Python and inline payloads are accepted; the venv
    redirector must not become an unowned intermediary. No retry on child failure.
    """
    command=list(command);log=Path(log).resolve();marker=Path(marker).resolve()
    if not command:raise ValueError('base Python executable required')
    if Path(command[0]).resolve()!=Path(sys._base_executable).resolve():
        raise ValueError('base Python executable required')
    if command[1:6]!=['-I','-B','-X','utf8','-c'] or len(command)<7:
        raise ValueError('isolated inline Python payload required')
    if log==marker:raise ValueError('distinct log and marker paths required')
    if log.exists() or marker.exists():raise ValueError('new child output paths required')
    if not 0<poll_seconds<=1:raise ValueError('poll interval must be in (0,1]')
    if should_stop():raise KeyboardInterrupt('explicit execution stop')
    index=6
    payload=command[index]
    # This wait executes before imports or descendants in the supplied payload.
    command[index]=(f"import pathlib,time\n_gate=pathlib.Path({str(marker)!r})\n"
        "while not _gate.exists():time.sleep(.01)\n"
        f"exec(compile({payload!r},'<owned-payload>','exec'))\n")
    job=_WindowsJob();child=None;assigned=False;stopped=False
    try:
        with log.open('xb') as stream:
            child=subprocess.Popen(command,cwd=cwd,env=env,stdin=subprocess.DEVNULL,
                stdout=stream,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
            job.assign(child);assigned=True
            if should_stop():
                stopped=True;job.terminate()
            else:
                with marker.open('x',encoding='ascii') as gate:gate.write('owned\n')
            while child.poll() is None:
                if should_stop():
                    stopped=True;job.terminate();break
                if on_poll:on_poll(child.pid)
                time.sleep(poll_seconds)
            returncode=child.wait(timeout=8)
            if on_poll:on_poll(child.pid)
            return dict(pid=child.pid,returncode=returncode,stopped=stopped)
    finally:
        # Closing an assigned job also removes any surviving owned descendants.
        job.close()
        if child is not None and child.poll() is None:
            if not assigned:child.terminate()  # Only the waiting base process exists.
            child.wait(timeout=8)
