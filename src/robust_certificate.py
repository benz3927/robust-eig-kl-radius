"""Primal/dual certificates for empirical KL robust means.

Bounds are mathematical certificates in exact arithmetic; floating-point roundoff
is not enclosed by interval arithmetic. This is independent of the frozen Exp 20
solver and does not change its observations or selection rule.
"""
import numpy as np
from scipy.special import logsumexp


def robust_mean_certificate(values, eps, atol=1e-9, max_iterations=200):
    """Return (lower, upper) with upper-lower <= atol, or raise.

    The feasible tilted mean bounds the infimum from above. Any dual multiplier
    bounds it from below. Handles zero radius and the minimum saturation case.
    """
    x=np.asarray(values,dtype=float)
    if x.ndim!=1 or not len(x) or not np.all(np.isfinite(x)):
        raise ValueError('a finite nonempty one-dimensional sample is required')
    if not np.isfinite(eps) or eps<0 or not np.isfinite(atol) or atol<=0:
        raise ValueError('finite eps>=0 and atol>0 required')
    low=float(x.min());span=float(np.ptp(x));n=len(x)
    if eps==0 or span==0:
        m=float(x.mean());return m,m
    if eps>=np.log(n/np.count_nonzero(x==low)):
        return low,low
    z=(x-low)/span
    def quantities(beta):
        lp=-beta*z;ln=logsumexp(lp);w=np.exp(lp-ln)
        mean=float(w@z);kl=float(np.log(n)-ln-beta*mean)
        dual=float(-(ln-np.log(n)+eps)/beta)
        return mean,kl,dual
    left=0.;right=1.;upper=float(z.mean());lower=0.
    for _ in range(max_iterations):
        mean,kl,dual=quantities(right);lower=max(lower,dual)
        if kl>=eps:break
        left=right;upper=min(upper,mean);right*=2
    else:raise ArithmeticError('failed to bracket KL constraint')
    for _ in range(max_iterations):
        mid=(left+right)/2;mean,kl,dual=quantities(mid);lower=max(lower,dual)
        if kl<=eps:left=mid;upper=min(upper,mean)
        else:right=mid
        if (upper-lower)*span<=atol:
            return low+span*lower,low+span*upper
    raise ArithmeticError('requested primal/dual tolerance not achieved')
