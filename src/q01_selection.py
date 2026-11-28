"""Simulation-only, common-radius selector for the finite-design Q01 target.

No exact EIG, true best design, or actual-prior observations enter the rule.
All rules reuse the same NMC/PCE likelihood evaluations; the cap is N**(-1/2).
"""
import numpy as np
from scipy.special import logsumexp


def robust_mean_batch(values, eps, iterations=45):
    """Empirical KL minimum, vectorized over all axes except the final sample axis.

    Uses the monotone KL of the exponential tilt instead of a scalar optimizer.
    Handles zero radius, constant samples, and the lambda=0 saturation limit.
    """
    d = np.asarray(values, dtype=float)
    if d.ndim < 1 or d.shape[-1] == 0 or not np.all(np.isfinite(d)):
        raise ValueError('finite, nonempty sample arrays required')
    e = np.broadcast_to(np.asarray(eps, dtype=float), d.shape[:-1])
    if np.any(e < 0) or not np.all(np.isfinite(e)):
        raise ValueError('radii must be finite and nonnegative')
    if np.all(e == 0):
        return d.mean(axis=-1)
    low = d.min(axis=-1); span = np.ptp(d,axis=-1)
    z = (d-low[...,None])/np.maximum(span[...,None],1e-300)
    n=d.shape[-1]
    saturation=np.log(n/np.sum(d==low[...,None],axis=-1))
    active=(span>0)&(e>0)&(e<saturation)
    def tilt(beta):
        logits=-beta[...,None]*z
        lnorm=logsumexp(logits,axis=-1)
        w=np.exp(logits-lnorm[...,None])
        ez=np.sum(w*z,axis=-1)
        kl=np.log(n)-lnorm-beta*ez
        return ez,kl
    left=np.zeros_like(e);right=np.ones_like(e)
    for _ in range(60):
        grow=active&(tilt(right)[1]<e)
        if not np.any(grow):break
        right=np.where(grow,2*right,right)
    else:raise ArithmeticError('failed to bracket tilt')
    for _ in range(iterations):
        mid=(left+right)/2
        left=np.where(tilt(mid)[1]<e,mid,left)
        right=np.where(tilt(mid)[1]>=e,mid,right)
    # The feasible side gives an upper numerical approximation to the infimum.
    candidate=low+span*tilt(left)[0]
    return np.where(e==0,d.mean(axis=-1),np.where(active,candidate,low))


def capped_discrepancy_radius(upper, lower):
    """One shared radius per replicate, using design x sample traces.

    Mean estimator gap / mean(sum of empirical SDs) matches the first-order
    min/max robustness penalties. Cap at N**(-1/2) to enforce vanishing radius.
    This is a discrepancy heuristic, not a confidence-coverage theorem.
    """
    u,l=np.asarray(upper,float),np.asarray(lower,float)
    if u.shape!=l.shape or u.ndim<2 or u.shape[-1]<2:
        raise ValueError('matching arrays (..., designs, N>=2) required')
    gap=np.maximum((u.mean(axis=-1)-l.mean(axis=-1)).mean(axis=-1),0)
    scale=(u.std(axis=-1,ddof=1)+l.std(axis=-1,ddof=1)).mean(axis=-1)
    raw=.5*np.divide(gap,scale,out=np.zeros_like(gap),where=scale>0)**2
    return np.minimum(raw,u.shape[-1]**(-.5))


def finite_channel_family(reliability=.70, rare_noise=.02):
    """Four-state categorical example: rare-state sensor vs symmetric sensor.

    Open reliability/noise ranges define a family, not just one fitted matrix.
    Exact channel EIG is for external evaluation, never radius selection.
    """
    if not 0<rare_noise<.25 or not .25<reliability<1:
        raise ValueError('probabilities outside the declared family')
    rare=np.empty((4,4));rare[0]=[1-3*rare_noise,rare_noise,rare_noise,rare_noise]
    rare[1:]=[rare_noise,(1-rare_noise)/3,(1-rare_noise)/3,(1-rare_noise)/3]
    symmetric=np.full((4,4),(1-reliability)/3);np.fill_diagonal(symmetric,reliability)
    return np.stack([rare,symmetric])


def channel_eig(channels):
    """External reference evaluation under a uniform four-state prior."""
    a=np.asarray(channels,float)
    return np.mean(np.sum(a*np.log(a/a.mean(axis=1)[:,None,:]),axis=-1),axis=-1)


def channel_traces(channels,n,m,n2=5,reps=1,rng=None,shared=True):
    """Joint NMC/PCE traces; one shared inner prior sample per design by default.

    Returns (upper, lower, likelihood_evaluations_per_replicate).
    Cost = K*N*N2*(M+1). Own likelihood appears in BOTH estimators but is
    evaluated ONCE. No calibration or validation likelihood calls occur.
    """
    if n<2 or m<1 or n2<1 or reps<1:raise ValueError('invalid sample counts')
    a=np.asarray(channels,float);gen=np.random.default_rng(rng);k,t,ycount=a.shape
    u=np.empty((reps,k,n));l=np.empty_like(u);evaluations=0
    for j in range(k):
        th=gen.integers(t,size=(reps,n))
        probs=a[j,th]
        y=np.sum(gen.random((reps,n,n2))[...,None]>np.cumsum(probs,axis=-1)[:,:,None,:],axis=-1)
        y=np.minimum(y,ycount-1)
        own=a[j,th[...,None],y];evaluations+=own.size
        inner_th=gen.integers(t,size=(reps,1,1,m) if shared else (reps,n,n2,m))
        inner=a[j,inner_th,y[...,None]];evaluations+=inner.size
        evidence=inner.mean(axis=-1)
        u[:,j]=np.log(own/evidence).mean(axis=-1)
        l[:,j]=np.log(own/((inner.sum(axis=-1)+own)/(m+1))).mean(axis=-1)
    expected=k*n*n2*(m+1)
    assert evaluations==reps*expected
    return u,l,expected
