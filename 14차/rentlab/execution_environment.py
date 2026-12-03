"""Actual Windows memory/disk observations and loaded native pool limits."""
import ctypes
from ctypes import wintypes as w
import os
import shutil
from .runtime import now


def resource_snapshot(output_parent):
    if os.name!='nt':raise RuntimeError('Windows memory observation required')
    class Memory(ctypes.Structure):
        _fields_=[('length',w.DWORD),('load',w.DWORD)]+[(name,ctypes.c_ulonglong) for name in
            ('total_physical','available_physical','total_page','available_page',
             'total_virtual','available_virtual','available_extended')]
    memory=Memory();memory.length=ctypes.sizeof(memory)
    function=ctypes.WinDLL('kernel32',use_last_error=True).GlobalMemoryStatusEx
    function.argtypes=[ctypes.POINTER(Memory)];function.restype=w.BOOL
    if not function(ctypes.byref(memory)):raise ctypes.WinError(ctypes.get_last_error())
    return dict(observed_at=now(),available_memory_bytes=int(memory.available_physical),
        total_memory_bytes=int(memory.total_physical),free_disk_bytes=int(shutil.disk_usage(output_parent).free),
        interpretation='instantaneous_available_resources_not_reserved_or_peak_guarantee')


def checked_threadpools(reader=None):
    if reader is None:
        from threadpoolctl import threadpool_info
        reader=threadpool_info
    pools=reader()
    if not isinstance(pools,list) or not pools:raise ValueError('loaded native threadpool evidence missing')
    for pool in pools:
        count=pool.get('num_threads') if isinstance(pool,dict) else None
        if type(count) is not int or not 1<=count<=2:
            raise ValueError('actual native threadpool exceeds or lacks thread budget')
    return pools
