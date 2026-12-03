"""Measure completed outer model.fit calls without changing their arguments or results."""
from contextlib import contextmanager
from functools import wraps
import os
from pathlib import Path
import time
import threading
from .runtime import atomic_json, now

_ACTIVE=False

@contextmanager
def track_fits(path, *, token, expected, should_stop, thread_check=None):
    from sklearn.pipeline import Pipeline
    from sklearn.dummy import DummyRegressor
    global _ACTIVE
    if _ACTIVE:raise ValueError('fit telemetry already active')
    if type(expected) is not int or expected<0:raise ValueError('planned fit count required')
    path=Path(path)
    if path.exists():raise ValueError('new fit telemetry path required')
    state=dict(token=token,pid=os.getpid(),status='running',expected=expected,started=0,completed=0,events=[])
    atomic_json(path,state)
    original_pipeline=Pipeline.fit;original_dummy=DummyRegressor.fit
    depth=threading.local()
    outer_lock=threading.Lock()
    def measured(original, pipeline):
        @wraps(original)
        def wrapped(model,*args,**kwargs):
            # Internal preprocessing pipelines are not additional model fits.
            if pipeline and 'model' not in model.named_steps:return original(model,*args,**kwargs)
            if getattr(depth,'active',False):return original(model,*args,**kwargs)
            if not outer_lock.acquire(blocking=False):raise ValueError('parallel model fit is not allowed')
            try:
                return outer(model,original,pipeline,args,kwargs)
            finally:
                outer_lock.release()
        return wrapped
    def outer(model,original,pipeline,args,kwargs):
            if should_stop():raise KeyboardInterrupt('explicit execution stop')
            if thread_check:thread_check()
            if state['started']>=expected:raise ValueError('unplanned model fit')
            estimator=model.named_steps['model'] if pipeline else model
            event=dict(model=type(estimator).__name__,started_at=now(),status='running')
            state['events'].append(event);state['started']+=1;atomic_json(path,state)
            start=time.perf_counter()
            depth.active=True
            try:
                result=original(model,*args,**kwargs)
            except BaseException as error:
                event.update(status='failed',error_type=type(error).__name__)
                raise
            else:
                event['status']='completed';state['completed']+=1
            finally:
                depth.active=False
                event.update(seconds=time.perf_counter()-start,finished_at=now())
                atomic_json(path,state)
            if thread_check:thread_check()
            if should_stop():raise KeyboardInterrupt('explicit execution stop')
            return result
    _ACTIVE=True
    Pipeline.fit=measured(original_pipeline,True);DummyRegressor.fit=measured(original_dummy,False)
    try:
        yield state
    except BaseException as error:
        state.update(status='stopped_by_user' if isinstance(error,KeyboardInterrupt) else 'failed',
                     error_type=type(error).__name__)
        atomic_json(path,state)
        raise
    else:
        if state['completed']!=expected:
            state['status']='incomplete';atomic_json(path,state)
            raise ValueError('incomplete planned fit count')
        state['status']='completed';atomic_json(path,state)
    finally:
        Pipeline.fit=original_pipeline;DummyRegressor.fit=original_dummy;_ACTIVE=False
