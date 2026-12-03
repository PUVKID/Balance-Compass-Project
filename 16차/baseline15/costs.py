"""Long-only exact self-financing proportional risky-asset transaction costs."""
import math
def require(ok,message):
 if not ok:raise ValueError(message)
def finite(x):return type(x) in (int,float) and math.isfinite(x)
def weights(values):
 require(len(values)>0 and all(finite(x) and x>=0 for x in values),'Nonnegative finite risky weights required')
 require(math.fsum(values)<=1,'Leverage not allowed, including positive rounding excess')
def rebalance(wealth,current,target,cost_rate):
 require(finite(wealth) and wealth>0,'Positive finite pre-trade wealth required')
 require(len(current)==len(target),'Weight dimensions differ');weights(current);weights(target)
 require(finite(cost_rate) and 0<=cost_rate<1,'Cost rate must be in [0,1)')
 def turnover(k):return math.fsum(abs((1-k)*w-u) for w,u in zip(target,current))
 initial=turnover(0.)
 if cost_rate==0 or initial==0:k=0.
 else:
  lo,hi=0.,1.
  for _ in range(64):
   mid=(lo+hi)/2
   if mid-cost_rate*turnover(mid)>0:hi=mid
   else:lo=mid
  # Lower bracket stays strictly below one even at the last binary float <1.
  k=lo
 net=wealth*(1-k);risky=[net*w for w in target];cash=net*(1-math.fsum(target));fee=wealth*k
 require(0<=k<1 and net>0,'Unable to represent a positive post-cost remainder')
 require(all(math.isfinite(x) for x in [net,cash,fee,*risky]),'Nonfinite holdings')
 require(math.isclose(math.fsum(risky)+cash+fee,wealth,rel_tol=1e-11,abs_tol=1e-10),'Wealth conservation failed')
 actual_fee=cost_rate*math.fsum(abs(new-wealth*u) for new,u in zip(risky,current))
 require(math.isclose(fee,actual_fee,rel_tol=1e-10,abs_tol=1e-10),'Implicit cost identity failed')
 return {'wealth_after_cost':net,'risky':risky,'cash':cash,'fee':fee,'cost_fraction':k,'risky_turnover_fraction':turnover(k)}
def mark_to_market(risky,cash,returns,rf):
 require(len(risky)==len(returns) and len(risky)>0,'Holdings dimensions differ')
 require(all(finite(x) and x>=0 for x in [cash,*risky]),'Invalid holdings')
 require(all(finite(x) and x>=-1 for x in [rf,*returns]),'Simple returns must be finite and >=-1')
 updated=[h*(1+r) for h,r in zip(risky,returns)];cash_after=cash*(1+rf);wealth=math.fsum(updated)+cash_after
 require(math.isfinite(wealth) and wealth>=0,'Invalid marked wealth')
 return {'risky':updated,'cash':cash_after,'wealth':wealth}
