"""A bounded-score non-degradation guard, distinct from scalar-radius calibration."""
import numpy as np


def guarded_choice(traces, proposed, score_range, delta=.05, validation_fraction=.5):
    """Fallback to full-budget zero unless a uniform validation bound favors proposed.

    traces (...,K,N) have independent outer terms of common known range length R.
    All K(K-1) ordered comparisons are covered, so proposed and baseline may depend
    on ALL traces, including validation. No held-out independence of choice is
    assumed. Return choice and diagnostic arrays. No extra model evaluations.
    """
    x=np.asarray(traces,float)
    if x.ndim<2 or x.shape[-2]<2 or x.shape[-1]<4 or not np.all(np.isfinite(x)):
        raise ValueError('finite (...,K>=2,N>=4) traces required')
    if not np.isfinite(score_range) or score_range<=0 or not 0<delta<1 or not 0<validation_fraction<1:
        raise ValueError('positive known range and fractions/probability in (0,1) required')
    k,n=x.shape[-2:];nv=max(2,int(n*validation_fraction))
    p=np.broadcast_to(np.asarray(proposed),x.shape[:-2])
    if not np.issubdtype(p.dtype,np.integer) or np.any(p<0) or np.any(p>=k):raise ValueError('invalid proposed indices')
    base=x.mean(-1).argmax(-1);v=x[...,-nv:].mean(-1)
    def take(index):return np.take_along_axis(v,index[...,None],axis=-1)[...,0]
    diff=take(p)-take(base)
    # Each ordered paired difference has interval length at most 2R.
    margin=score_range*np.sqrt(2*np.log(k*(k-1)/delta)/nv)
    switch=(p!=base)&(diff>margin)
    return dict(choice=np.where(switch,p,base),baseline=base,switched=switch,
                validation_difference=diff,lower_bound=diff-margin,margin=margin,
                validation_count=nv,delta=delta)
