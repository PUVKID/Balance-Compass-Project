"""Signal-time trade decision. Candidate holdings are estimates, not execution orders."""
import math
import numbers
from baseline15.costs import rebalance

def _scalar(value, name):
    if isinstance(value, bool) or not isinstance(value, numbers.Real) or not math.isfinite(value):
        raise ValueError(name + ' must be a finite real scalar')
    return float(value)

def _vector(values, name):
    try:
        result = [_scalar(value, name) for value in values]
    except (TypeError, OverflowError):
        raise ValueError(name + ' must be a one-dimensional numeric vector') from None
    if not result:
        raise ValueError(name + ' must not be empty')
    return result

def decide_rebalance(wealth,current,target,mu,halfwidth,rf,cost_rate,penalty):
    wealth = _scalar(wealth, 'wealth')
    rf = _scalar(rf, 'rf')
    cost_rate = _scalar(cost_rate, 'cost_rate')
    penalty = _scalar(penalty, 'penalty')
    if wealth <= 0 or rf < -1 or not 0 <= cost_rate < 1 or penalty < 0:
        raise ValueError('Invalid scalar domain')
    u, v, forecast, width = [_vector(x, n) for x, n in
        [(current,'current'),(target,'target'),(mu,'mu'),(halfwidth,'halfwidth')]]
    if len({len(x) for x in (u,v,forecast,width)}) != 1 or any(x < 0 for x in width):
        raise ValueError('Invalid vector dimensions or interval widths')
    candidate = rebalance(wealth, u, v, cost_rate)
    k = candidate['cost_fraction']
    delta = [(1-k)*w-old for w,old in zip(v,u)]
    cash_delta = (1-k)*(1-math.fsum(v))-(1-math.fsum(u))
    gain = math.fsum([-k, cash_delta*rf, *[d*m for d,m in zip(delta,forecast)]])
    margin = penalty*math.fsum(w*abs(d) for w,d in zip(width,delta))
    if not math.isfinite(gain) or not math.isfinite(margin):
        raise ValueError('Nonfinite policy calculation')
    return dict(trade=gain>margin, expected_gain=gain, risk_margin=margin,
                fee_fraction=k, candidate_trade=candidate)
