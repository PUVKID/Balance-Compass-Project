"""Frozen unit/sign/maturation definitions; no candidate or strategy selection here."""
import math
import numpy as np
from baseline15.evaluation import expected_shortfall, circular_block_indices

def paired(*arrays):
    values=[np.asarray(x,dtype=float) for x in arrays]
    if not values or not values[0].size or any(x.shape!=values[0].shape or not np.isfinite(x).all() for x in values):
        raise ValueError('Finite same-shape nonempty arrays required')
    return values

def point_metrics(truth,pred,baseline):
    y,p,b=paired(truth,pred,baseline)
    error=p-y;mse=float(np.mean(error**2));base_mse=float(np.mean((b-y)**2))
    return dict(mae=float(np.mean(abs(error))),rmse=math.sqrt(mse),mse=mse,
                mse_difference=mse-base_mse,r2_baseline=None if base_mse==0 else 1-mse/base_mse)

def interval_metrics(truth,pred,halfwidth,alpha=.1):
    y,p,h=paired(truth,pred,halfwidth)
    if (h<0).any() or not 0<alpha<1:raise ValueError('Invalid interval domain')
    lower=p-h;upper=p+h;covered=(y>=lower)&(y<=upper)
    score=2*h+(2/alpha)*(np.maximum(lower-y,0)+np.maximum(y-upper,0))
    return dict(coverage=float(covered.mean()),width=float((2*h).mean()),
        interval_score=float(score.mean()),date_coverage=covered.mean(axis=1).tolist() if y.ndim==2 else covered.astype(float).tolist())

def calibrated_widths(dates,truth,pred,sigma,evaluation_targets,window=252,alpha=.1,normalized=True):
    d=np.asarray(dates);y,p,s=paired(truth,pred,sigma);targets=np.asarray(evaluation_targets)
    if d.ndim!=1 or d.dtype.kind not in 'iu' or y.ndim!=2 or len(d)!=len(y) or (d[1:]<=d[:-1]).any() or (s<0).any():
        raise ValueError('Invalid residual panel')
    if targets.ndim!=1 or targets.dtype.kind not in 'iu' or (targets[1:]<=targets[:-1]).any() or not np.isin(targets,d).all():
        raise ValueError('Invalid evaluation targets')
    if isinstance(window,bool) or not isinstance(window,int) or window<1 or not 0<alpha<1:
        raise ValueError('Invalid calibration parameters')
    s=np.maximum(s,.0001)
    residual=abs(y-p)/(s if normalized else 1.)
    lookup={int(day):i for i,day in enumerate(d)};out=[]
    for target in targets:
        ix=np.flatnonzero(d<=int(target)-2)[-window:]
        if len(ix)!=window:raise ValueError('Insufficient matured date pool')
        values=residual[ix].ravel();rank=math.ceil((len(values)+1)*(1-alpha))
        if rank>len(values):raise ValueError('Unavailable conformal rank')
        radius=float(np.partition(values,rank-1)[rank-1])
        out.append(radius*s[lookup[int(target)]] if normalized else np.full(y.shape[1],radius))
    return np.asarray(out)

def primary_effects(band,ai,coverage):
    b,a,c=paired(band,ai,coverage)
    if b.ndim!=1 or (b<-1).any() or (a<-1).any() or (c<0).any() or (c>1).any():raise ValueError('Invalid primary arrays')
    return np.array([(b-a).mean(),expected_shortfall(a)-expected_shortfall(b),c.mean()-.9])

def conditional_intervals(band,ai,coverage,repetitions=9999,block=20,seed=16001,control=None):
    b,a,c=paired(band,ai,coverage);point=primary_effects(b,a,c)
    if isinstance(repetitions,bool) or not isinstance(repetitions,int) or repetitions<1:raise ValueError('Invalid draw count')
    draws=np.empty((repetitions,3));rng=np.random.default_rng(seed)
    for i in range(repetitions):
        if control is not None and control() is not True:raise RuntimeError('User control blocks inference')
        ix=circular_block_indices(len(b),block,rng)
        draws[i]=primary_effects(b[ix],a[ix],c[ix])
    tail=.05/6;limits=np.quantile(draws,[tail,1-tail],axis=0,method='linear').T
    return dict(effects=point.tolist(),intervals=limits.tolist(),tail=tail,family=3,
        repetitions=repetitions,block=block,seed=seed,conditional_on_fixed_paths=True,
        model_selection_repeated=False,support=[bool(limits[0,0]>0),bool(limits[1,0]>0),bool(limits[2,0]>-.02 and limits[2,1]<.02)])

def portfolio_metrics(path,rf):
    daily,cash=paired(path['net_returns'],rf)
    _,gross=paired(daily,path['gross_returns'])
    if daily.ndim!=1 or (daily<-1).any():raise ValueError('Invalid daily returns')
    wealth=np.asarray(path['wealth'],dtype=float)
    if wealth.shape!=daily.shape or not np.isfinite(wealth).all() or (wealth<0).any():raise ValueError('Invalid wealth path')
    anchored=np.r_[1.,wealth];peak=np.maximum.accumulate(anchored)
    excess=daily-cash;sd=float(excess.std(ddof=1)) if len(daily)>1 else 0.
    fee=np.asarray(path['fees'],dtype=float);turnover=np.asarray(path['turnover'],dtype=float)
    if fee.shape!=daily.shape or turnover.shape!=daily.shape or not np.isfinite(fee).all() or not np.isfinite(turnover).all() or (fee<0).any() or (turnover<0).any():
        raise ValueError('Invalid accounting ledger')
    return dict(terminal_wealth=float(wealth[-1]),net_mean=float(daily.mean()),
        gross_mean=float(gross.mean()),cagr=float(wealth[-1]**(252/len(daily))-1),
        annual_volatility=float(daily.std(ddof=1)*math.sqrt(252)) if len(daily)>1 else None,
        rf_sharpe=None if sd==0 else float(math.sqrt(252)*excess.mean()/sd),
        es95=expected_shortfall(daily),mdd=float(np.max(1-anchored/peak)),
        cost_amount=float(fee.sum()),turnover_sum=float(turnover.sum()),
        turnover_daily_mean=float(turnover.mean()),turnover_annualized=float(turnover.mean()*252),
        trades=sum(t['kind']=='rebalance' for t in path['trades']),
        entries=sum(t['kind']=='entry' for t in path['trades']),
        liquidations=sum(t['kind']=='liquidation' for t in path['trades']))
