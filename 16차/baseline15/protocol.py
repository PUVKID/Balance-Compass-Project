"""Frozen-candidate preparation; no returns or performance inspected here."""
import math
import numpy as np

CANDIDATES={
 'ridge_001':{'family':'ridge','alpha':1.},
 'ridge_010':{'family':'ridge','alpha':10.},
 'ridge_100':{'family':'ridge','alpha':100.},
 'hgb_07':{'family':'hgb','max_leaf_nodes':7},
 'hgb_15':{'family':'hgb','max_leaf_nodes':15},
}

def quarter_plan():
    output=[]
    for stage,first,last in (('validation',2010,2014),('calibration',2015,2019),('test',2020,2025)):
        for year in range(first,last+1):
            for q in range(1,5):
                output.append({'stage':stage,'year':year,'quarter':q,
                    'candidates':list(CANDIDATES) if stage=='validation' else ['selected_ridge','selected_hgb']})
    return output

def selection_mask(target_indices,first_calibration_target):
    return np.asarray(target_indices)<=first_calibration_target-2

def allocation(mu,sigma,q,mode):
    mu=np.asarray(mu,dtype=float);sigma=np.asarray(sigma,dtype=float)
    if mu.ndim!=1 or not len(mu) or sigma.shape!=mu.shape or not np.isfinite(mu).all() or not np.isfinite(sigma).all() or (sigma<0).any() or not math.isfinite(q) or q<0:
        raise ValueError('invalid forecast or uncertainty vector')
    score=np.clip(mu/.002,-5,5)
    penalty=q*np.maximum(sigma,.0001)/.02
    if mode=='penalized':score=score-penalty
    elif mode=='risk_only':score=-penalty
    elif mode=='equal':score=np.zeros_like(mu)
    elif mode!='ai':raise ValueError('unknown allocation')
    raw=np.exp(score-score.max());w=raw/math.fsum(map(float,raw))
    # Represent full risky exposure conservatively; never rely on cost-engine clipping.
    while math.fsum(map(float,w))>1:
        largest=int(np.argmax(w));w[largest]=np.nextafter(w[largest],0.)
    return w

def model_factory(candidate):
    params=CANDIDATES[candidate]
    if params['family']=='ridge':
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import Ridge
        return make_pipeline(StandardScaler(),Ridge(alpha=params['alpha']))
    from sklearn.ensemble import HistGradientBoostingRegressor
    return HistGradientBoostingRegressor(max_iter=60,learning_rate=.1,
        max_leaf_nodes=params['max_leaf_nodes'],min_samples_leaf=50,max_bins=32,
        l2_regularization=1.,early_stopping=False,random_state=42)
