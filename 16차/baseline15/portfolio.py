"""Daily accounting. targets[t] was signalled at t-2, executed at t-1 close."""
import math
import numpy as np
from .costs import rebalance, mark_to_market

def current_weights(risky,cash,wealth):
    if wealth<=0 or cash<0 or any(h<0 or not math.isfinite(h) for h in risky) or not math.isfinite(cash) or not math.isfinite(wealth):
        raise ValueError('invalid marked holdings')
    if math.fsum(risky)+cash!=wealth:raise ValueError('wealth must equal actual marked holdings')
    w=[float(h/wealth) for h in risky]
    # Each quotient is rounded independently; a sum one ULP above1 is possible.
    # Only decrease the largest quotient by representable ULPs. Dollar holdings
    # and wealth remain untouched, and the cost engine checks conservation.
    while math.fsum(w)>1:
        largest=max(range(len(w)),key=w.__getitem__);w[largest]=math.nextafter(w[largest],0.)
    return w

def simulate(returns, rf, targets, cost_rate=.0005, every=5, control=None):
    r=np.asarray(returns,dtype=float); riskfree=np.asarray(rf,dtype=float); w=np.asarray(targets,dtype=float)
    if r.ndim!=2 or not r.size or w.shape!=r.shape or riskfree.shape!=(len(r),):
        raise ValueError('panel dimensions')
    if not np.isfinite(r).all() or (r < -1).any() or not np.isfinite(riskfree).all() or (riskfree < -1).any():
        raise ValueError('simple returns domain')
    if not isinstance(every,int) or every<1 or not 0<=cost_rate<1 or not math.isfinite(cost_rate):
        raise ValueError('invalid cost or rebalance schedule')
    if not np.isfinite(w).all() or (w<0).any() or any(math.fsum(map(float,row))>1 for row in w):
        raise ValueError('invalid target weights')
    risky=[0.]*r.shape[1]; cash=1.; wealth=1.; path=[]; daily=[]; fees=[]; trades=[]
    for t in range(len(r)):
        if control is not None and control() is not True:raise RuntimeError('user control blocks portfolio accounting')
        before=wealth; fee=0.
        if wealth==0:
            path.append(0.); daily.append(0.); fees.append(0.); continue
        if t%every==0:
            current=current_weights(risky,cash,wealth)
            trade=rebalance(float(wealth),current,list(map(float,w[t])),float(cost_rate))
            risky=trade['risky']; cash=trade['cash']; fee+=trade['fee']
            trades.append({'target_index':t,'kind':'rebalance','fee':trade['fee']})
        marked=mark_to_market(risky,cash,list(map(float,r[t])),float(riskfree[t]))
        risky,cash,wealth=marked['risky'],marked['cash'],marked['wealth']
        if t==len(r)-1 and wealth>0:
            trade=rebalance(float(wealth),current_weights(risky,cash,wealth),[0.]*len(risky),float(cost_rate))
            risky,cash,wealth=trade['risky'],trade['cash'],trade['wealth_after_cost']
            fee+=trade['fee']; trades.append({'target_index':t,'kind':'liquidation','fee':trade['fee']})
        net=wealth/before-1
        if not math.isfinite(net) or net < -1: raise ValueError('invalid net return')
        path.append(wealth); daily.append(net); fees.append(fee)
    return {'wealth':np.array(path),'net_returns':np.array(daily),'fees':np.array(fees),'trades':trades}
