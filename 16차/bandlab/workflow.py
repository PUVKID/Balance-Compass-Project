"""Development-only model selection and absolute-date fit materialization."""
import numpy as np
from .plan import FAMILIES,candidates,feature_indices
from baseline15.features import features_at,training_targets

def quarter_targets(dates,year,quarter):
    if isinstance(year,bool) or not isinstance(year,int) or not isinstance(quarter,int) or not 1<=quarter<=4:
        raise ValueError('Invalid quarter')
    d=np.asarray(dates)
    if d.ndim!=1 or d.dtype.kind!='U' or (d[1:]<=d[:-1]).any():raise ValueError('Invalid calendar dates')
    first=f'{year}{3*quarter-2:02d}01';last=f'{year}{3*quarter:02d}31'
    result=np.flatnonzero((d>=first)&(d<=last))
    if not len(result):raise ValueError('Declared quarter has no dates')
    return result

def training_indices(first_target,first_training_target,window):
    ix=training_targets(first_target,first_training_target)
    if window is not None:
        if isinstance(window,bool) or not isinstance(window,int) or window<1 or len(ix)<window:
            raise ValueError('Unavailable declared training window')
        ix=ix[-window:]
    return ix

def select_candidates(catalog,dates,truth,forecasts,first_calibration_target):
    d=np.asarray(dates);y=np.asarray(truth,dtype=float)
    if d.ndim!=1 or d.dtype.kind not in 'iu' or y.ndim!=2 or len(d)!=len(y) or (d[1:]<=d[:-1]).any() or not np.isfinite(y).all():
        raise ValueError('Invalid development predictions')
    if set(forecasts)!={c['id'] for c in catalog}:raise ValueError('Incomplete development candidates')
    cutoff=int(first_calibration_target)-2;mask=d<=cutoff
    if not mask.any():raise ValueError('No matured development labels')
    scores={}
    for c in catalog:
        pred=np.asarray(forecasts[c['id']],dtype=float)
        if pred.shape!=y.shape or not np.isfinite(pred).all():raise ValueError('Invalid development prediction shape')
        scores[c['id']]=float(abs(pred[mask]-y[mask]).mean())
    selected={f:min((c['id'] for c in catalog if c['family']==f),key=lambda cid:(scores[cid],cid)) for f in FAMILIES}
    primary=min((f for f in FAMILIES if f!='mean'),key=lambda f:(scores[selected[f]],selected[f]))
    return dict(selected=selected,primary_family=primary,mae=scores,
        max_selection_target=int(d[mask][-1]),selection_cutoff=cutoff,selection_uses_test=False)

def resolve_job(job,selection):
    catalog={c['id']:c for c in candidates()}
    selected=selection['selected'];primary=selection['primary_family']
    if set(selected)!=set(FAMILIES) or primary not in FAMILIES or primary=='mean':raise ValueError('Invalid frozen family selection')
    if any(cid not in catalog or catalog[cid]['family']!=f for f,cid in selected.items()):
        raise ValueError('Candidate selection crosses family boundary')
    family=primary if job['family']=='selected_primary' else job['family']
    cid=job['candidate'] if job['phase']=='development' else selected[family]
    if cid not in catalog or catalog[cid]['family']!=family:raise ValueError('Undeclared job candidate')
    return dict(job,family=family,candidate=catalog[cid],features=job.get('features','full'),window=job.get('window'))

def build_feature_cube(returns,rf,first_target,control=None):
    r=np.asarray(returns,dtype=float)
    if r.ndim!=2 or r.shape[1]!=49 or first_target<64:raise ValueError('49-industry feature contract')
    out=np.empty((len(r)-first_target,49,61),dtype=float)
    for offset,target in enumerate(range(first_target,len(r))):
        if control is not None and control() is not True:raise RuntimeError('User control blocks feature preparation')
        out[offset]=features_at(r,rf,target-2)
    return out

def materialize_job(job,dates,returns,cube,first_training_target):
    target=quarter_targets(dates,job['year'],job['quarter'])
    train=training_indices(int(target[0]),first_training_target,job.get('window'))
    cols=feature_indices()[job.get('features','full')]
    if cube.shape!=(len(dates)-first_training_target,49,61):raise ValueError('Feature cube does not match absolute target origin')
    X=cube[train-first_training_target][:,:,cols].reshape(-1,len(cols))
    y=np.asarray(returns)[train].reshape(-1)
    predict_X=cube[target-first_training_target][:,:,cols].reshape(-1,len(cols))
    # The calibration scale always uses the original observed 21-day own sigma,
    # even when that column is removed from the estimator's feature subset.
    sigma=np.maximum(cube[target-first_training_target,:,5],.0001)
    return dict(X=X,y=y,predict_X=predict_X,target_indices=target,
                sigma=sigma,train_first=int(train[0]),train_last=int(train[-1]))
