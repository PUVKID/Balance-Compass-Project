"""Protocol1 descriptive and conditional paired-date uncertainty calculations."""
import math
import numpy as np
from .features import matured_residual_targets

def conformal_radius(target_dates, normalized_residuals, origin, window=252, alpha=.1):
    dates=np.asarray(target_dates); errors=np.asarray(normalized_residuals,dtype=float)
    if errors.ndim!=2 or len(errors)!=len(dates) or not errors.shape[1] or not 0<alpha<1:
        raise ValueError('invalid calibration dimensions')
    selected=matured_residual_targets(dates,origin,window)
    values=errors[np.isin(dates,selected)].ravel()
    if not len(values) or not np.isfinite(values).all() or (values<0).any():
        raise ValueError('no valid matured calibration pool')
    rank=math.ceil((len(values)+1)*(1-alpha))
    if rank>len(values):raise ValueError('finite calibration rank unavailable')
    return float(np.partition(values,rank-1)[rank-1])

def expected_shortfall(returns):
    losses=-np.asarray(returns,dtype=float)
    count=math.ceil(.05*len(losses))
    return float(np.sort(losses)[-count:].mean())

def primary_effects(ai,ew,penalized,coverage):
    arrays=[np.asarray(x,dtype=float) for x in (ai,ew,penalized,coverage)]
    if any(a.ndim!=1 or not len(a) or not np.isfinite(a).all() for a in arrays) or any(a.shape!=arrays[0].shape for a in arrays):
        raise ValueError('paired finite same-date arrays required')
    a,e,p,c=arrays
    if (c<0).any() or (c>1).any() or any((x < -1).any() for x in (a,e,p)):
        raise ValueError('return/coverage domain')
    return np.array([(a-e).mean(),expected_shortfall(a)-expected_shortfall(p),c.mean()-.9])

def circular_block_indices(n,block,rng):
    if n<1 or block<1:raise ValueError('positive date and block counts required')
    starts=rng.integers(0,n,size=math.ceil(n/block))
    return ((starts[:,None]+np.arange(block))%n).ravel()[:n]

def conditional_intervals(ai,ew,penalized,coverage,repetitions=9999,block=20,seed=20261203,control=None):
    point=primary_effects(ai,ew,penalized,coverage)
    arrays=[np.asarray(x,dtype=float) for x in (ai,ew,penalized,coverage)]
    if repetitions<1:raise ValueError('positive bootstrap count required')
    draws=np.empty((repetitions,3));rng=np.random.default_rng(seed)
    for b in range(repetitions):
        if control is not None and control() is not True:raise RuntimeError('user control blocks bootstrap')
        ix=circular_block_indices(len(arrays[0]),block,rng)
        draws[b]=primary_effects(*(a[ix] for a in arrays))
    tail=.05/(2*3)
    limits=np.quantile(draws,[tail,1-tail],axis=0,method='linear')
    return {'effects':point.tolist(),'intervals':limits.T.tolist(),'family':3,'tail':tail,
            'repetitions':repetitions,'block':block,'seed':seed,
            'conditional_on_fixed_paths':True,'model_selection_repeated':False}
