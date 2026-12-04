"""Protocol1 features at close i; target return is i+2, never i+1."""
import numpy as np

def integer(value,minimum=0):
    return isinstance(value,(int,np.integer)) and not isinstance(value,(bool,np.bool_)) and value>=minimum

def features_at(returns, rf, origin):
    r=np.asarray(returns,dtype=float); cash=np.asarray(rf,dtype=float)
    if r.ndim!=2 or r.shape[1]<1 or cash.shape!=(len(r),):
        raise ValueError('panel/RF dimensions')
    if not integer(origin,62) or origin>=len(r):
        raise ValueError('63 observed trading dates required')
    # Validate only the observable window; never inspect future outcomes here.
    past=r[origin-62:origin+1]
    if not np.isfinite(past).all() or (past < -1).any() or not np.isfinite(cash[origin]) or cash[origin]<-1:
        raise ValueError('nonfinite or invalid observed returns')
    market=past.mean(axis=1)
    columns=[past[-1],past[-2]]
    columns.extend(past[-w:].mean(axis=0) for w in (5,21,63))
    columns.extend(past[-w:].std(axis=0,ddof=1) for w in (21,63))
    columns.extend(np.prod(1+past[-w:],axis=0)-1 for w in (5,21))
    columns.extend(np.full(r.shape[1],value) for value in (market[-21:].mean(),market[-21:].std(ddof=1),cash[origin]))
    out=np.column_stack(columns+[np.eye(r.shape[1])])
    if not np.isfinite(out).all(): raise ValueError('nonfinite features')
    return out

def training_targets(first_target, first_training_target):
    """Quarter first signal is first_target-2; labels must have matured then."""
    if not integer(first_training_target,64) or not integer(first_target,66) or first_target<first_training_target+2:
        raise ValueError('invalid training target boundaries')
    return np.arange(first_training_target,first_target-1,dtype=np.int64)

def matured_residual_targets(available_targets, origin, window=252):
    targets=np.asarray(available_targets)
    if targets.ndim!=1 or not np.issubdtype(targets.dtype,np.integer) or (targets<0).any() or not integer(origin) or not integer(window,1):
        raise ValueError('invalid residual dates')
    if len(targets)>1 and (np.diff(targets)<=0).any():
        raise ValueError('residual target dates must be unique and increasing')
    return targets[targets<=origin][-window:]
