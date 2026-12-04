"""Build fixed-path intervals and strategy accounting after prediction stages."""
import numpy as np
from .evaluation import conformal_radius,conditional_intervals
from .protocol import allocation
from .portfolio import simulate

def interval_paths(cal_dates,cal_normalized_errors,targets,prediction,sigma,returns,control=None):
    cal_dates=np.asarray(cal_dates);targets=np.asarray(targets)
    pred=np.asarray(prediction,dtype=float);sigma=np.asarray(sigma,dtype=float);cal=np.asarray(cal_normalized_errors,dtype=float)
    if cal_dates.ndim!=1 or targets.ndim!=1 or not len(cal_dates) or not len(targets) or not np.issubdtype(cal_dates.dtype,np.integer) or not np.issubdtype(targets.dtype,np.integer):
        raise ValueError('integer target dates required')
    if (np.diff(cal_dates)<=0).any() or (np.diff(targets)<=0).any() or cal_dates[-1]>=targets[0]:
        raise ValueError('nonoverlapping increasing calibration/test dates required')
    if pred.ndim!=2 or pred.shape!=sigma.shape or len(pred)!=len(targets) or cal.shape!=(len(cal_dates),pred.shape[1]):
        raise ValueError('forecast dimensions')
    if (sigma<.0001).any() or not np.isfinite(sigma).all() or not np.isfinite(pred).all():raise ValueError('forecast domain')
    truth=np.asarray(returns,dtype=float)[targets]
    if truth.shape!=pred.shape or not np.isfinite(truth).all():raise ValueError('truth domain')
    errors=np.abs(truth-pred)/sigma
    available=np.concatenate([cal_dates,targets]);pool=np.concatenate([cal,errors])
    quantiles=[]
    for t in targets:
        if control is not None and control() is not True:raise RuntimeError('user control blocks interval accounting')
        quantiles.append(conformal_radius(available,pool,int(t)-2))
    q=np.array(quantiles)
    low=pred-q[:,None]*sigma;high=pred+q[:,None]*sigma
    coverage=((truth>=low)&(truth<=high)).mean(axis=1)
    width=high-low
    interval_score=width+20*np.maximum(low-truth,0)+20*np.maximum(truth-high,0)
    return {'q':q,'low':low,'high':high,'coverage_by_date':coverage,
            'mae':float(np.abs(truth-pred).mean()),'rmse':float(np.sqrt(np.square(truth-pred).mean())),
            'coverage':float(coverage.mean()),'width':float(width.mean()),'interval_score':float(interval_score.mean())}

def evaluate_family(cal_dates,cal_prediction,test_dates,test_prediction,bank,returns,rf,control=None,confirmatory=True):
    cal_sigma=np.maximum(bank[cal_dates-64,:,5],.0001)
    sigma=np.maximum(bank[test_dates-64,:,5],.0001)
    cal_errors=np.abs(returns[cal_dates]-cal_prediction)/cal_sigma
    interval=interval_paths(cal_dates,cal_errors,test_dates,test_prediction,sigma,returns,control)
    targets={mode:np.stack([allocation(mu,sd,float(q),mode) for mu,sd,q in zip(test_prediction,sigma,interval['q'])])
        for mode in ('ai','penalized','equal','risk_only')}
    simulations={}
    for cost in (0.,.0001,.0005,.001,.0025):
        if control is not None and control() is not True:raise RuntimeError('user control blocks next cost case')
        simulations[str(cost)]={mode:simulate(returns[test_dates],rf[test_dates],w,cost,5,control) for mode,w in targets.items()}
    main=simulations['0.0005']
    inference=conditional_intervals(main['ai']['net_returns'],main['equal']['net_returns'],main['penalized']['net_returns'],interval['coverage_by_date'],control=control) if confirmatory else {'status':'secondary_model_no_confirmatory_claim'}
    return interval,simulations,inference
