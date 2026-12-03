"""Two-clock accounting: signal j-2 fixes gate; execution j-1 prices quantities."""
import math
import numpy as np
from baseline15.costs import rebalance, mark_to_market
from baseline15.portfolio import current_weights
from .policy import decide_rebalance

def simulate_band(returns,rf,targets,mu,halfwidth,rf_origin,cost_rate=.0005,every=5,penalty=.05,control=None,mode='band'):
    r=np.asarray(returns,dtype=float);cash_returns=np.asarray(rf,dtype=float)
    w=np.asarray(targets,dtype=float);m=np.asarray(mu,dtype=float);h=np.asarray(halfwidth,dtype=float)
    origin_rf=np.asarray(rf_origin,dtype=float)
    if r.ndim!=2 or not r.size or any(x.shape!=r.shape for x in (w,m,h)) or any(x.shape!=(len(r),) for x in (cash_returns,origin_rf)):
        raise ValueError('Invalid panel dimensions')
    if any(not np.isfinite(x).all() for x in (r,cash_returns,w,m,h,origin_rf)) or (r<-1).any() or (cash_returns<-1).any() or (origin_rf<-1).any() or (h<0).any():
        raise ValueError('Invalid panel values')
    if isinstance(every,bool) or not isinstance(every,int) or every<1:
        raise ValueError('Invalid schedule')
    if mode not in ('band','periodic','buy_hold'):raise ValueError('Undeclared policy mode')
    # Validate every forecast/target before changing any holdings.
    for t in range(len(r)):
        decide_rebalance(1.,[0.]*r.shape[1],w[t],m[t],h[t],origin_rf[t],cost_rate,penalty)
    risky=[0.]*r.shape[1];cash=wealth=1.
    signal_history=[];decisions=[];trades=[]
    paths=[];net=[];gross=[];fees=[];turnover=[]
    for t in range(len(r)):
        if control is not None and control() is not True:
            raise RuntimeError('User control blocks portfolio accounting')
        start=wealth;daily_fee=daily_turnover=0.
        before_risky=list(risky)
        if wealth==0:
            paths.append(0.);net.append(0.);gross.append(0.);fees.append(0.);turnover.append(0.)
            signal_history.append([0.]*r.shape[1]);decisions.append(dict(target_index=t,trade=False,bankrupt=True))
            continue
        execution_weights=current_weights(risky,cash,wealth)
        scheduled=t%every==0
        if t==0:
            signal_weights=[0.]*r.shape[1]
        else:
            # At signal close j-2, the previously submitted order for j-1
            # has executed already, but return r[j-1] has not occurred.
            signal_weights=list(signal_history[t-1])
        decision=decide_rebalance(1.,signal_weights,w[t],m[t],h[t],origin_rf[t],cost_rate,penalty)
        do_trade=t==0 or (scheduled and (mode=='periodic' or (mode=='band' and decision['trade'])))
        if do_trade:
            actual=rebalance(float(wealth),execution_weights,list(map(float,w[t])),float(cost_rate))
            risky,cash=actual['risky'],actual['cash'];daily_fee+=actual['fee']
            daily_turnover+=actual['risky_turnover_fraction']
            trades.append(dict(target_index=t,kind='entry' if t==0 else 'rebalance',fee=actual['fee'],
                pre_trade_wealth=wealth,turnover_fraction=actual['risky_turnover_fraction']))
        # Store actual post-execution holdings BEFORE marking this target's return.
        signal_wealth=math.fsum(risky)+cash
        signal_history.append(current_weights(risky,cash,signal_wealth))
        decisions.append(dict(target_index=t,signal_origin_index=t-2,scheduled=scheduled,
            trade=do_trade,forced_entry=t==0,signal_gate=decision['trade'],
            signal_weights=signal_weights,execution_weights=execution_weights,
            expected_gain=decision['expected_gain'],risk_margin=decision['risk_margin'],
            estimated_fee_fraction=decision['fee_fraction'],
            before_trade_risky=before_risky,after_trade_risky=list(risky)))
        marked=mark_to_market(risky,cash,list(map(float,r[t])),float(cash_returns[t]))
        risky,cash,wealth=marked['risky'],marked['cash'],marked['wealth']
        if t==len(r)-1 and wealth>0:
            actual=rebalance(float(wealth),current_weights(risky,cash,wealth),[0.]*len(risky),float(cost_rate))
            trades.append(dict(target_index=t,kind='liquidation',fee=actual['fee'],
                pre_trade_wealth=wealth,turnover_fraction=actual['risky_turnover_fraction']))
            risky,cash,wealth=actual['risky'],actual['cash'],actual['wealth_after_cost']
            daily_fee+=actual['fee'];daily_turnover+=actual['risky_turnover_fraction']
        daily_net=wealth/start-1
        if not math.isfinite(daily_net) or daily_net < -1:
            raise ValueError('Invalid accounted return')
        paths.append(wealth);net.append(daily_net);gross.append(daily_net+daily_fee/start)
        fees.append(daily_fee);turnover.append(daily_turnover)
    return dict(wealth=np.array(paths),net_returns=np.array(net),gross_returns=np.array(gross),
        fees=np.array(fees),turnover=np.array(turnover),trades=trades,decisions=decisions)
