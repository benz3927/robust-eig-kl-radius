"""Total, numerically certified version of the Exp 19 plug-in selector.

Exp 20 remains frozen on its historical implementation. This implementation
specifies degenerate-data behavior and a numerical tolerance for Proposition 13.
It does not constitute a new confirmation experiment.
"""
from functools import lru_cache
import numpy as np
from scipy.stats import norm
from .robust_certificate import robust_mean_certificate


@lru_cache(maxsize=16)
def _normal_constants(k):
    z=np.linspace(-12,12,200001)
    f=norm.pdf(z)**2*norm.cdf(z)**(k-2)
    return float(np.trapezoid(f,z)),float(np.trapezoid(z*f,z))


def plugin_radius(traces):
    """One radius in [0,1/(2N)] per (..., K, N) array, K>=3,N>=2.

    With identical empirical spreads, define the radius as zero. This fills a
    0/0 corner case left unspecified in the original exploratory script.
    """
    x=np.asarray(traces,dtype=float)
    if x.ndim<2 or x.shape[-2]<3 or x.shape[-1]<2 or not np.all(np.isfinite(x)):
        raise ValueError('finite traces (..., K>=3, N>=2) required')
    k,n=x.shape[-2:];means=x.mean(axis=-1);sd=x.std(axis=-1,ddof=1)
    i,j=np.triu_indices(k,1)
    d=sd[...,i]-sd[...,j];s=sd[...,i]+sd[...,j]
    denom=(d*d).sum(axis=-1)
    r=np.divide((d*d*s).sum(axis=-1),denom,out=np.zeros_like(denom),where=denom>0)
    tau2=np.maximum(means.var(axis=-1,ddof=1)-(sd*sd).mean(axis=-1)/n,1e-12)
    a,jc=_normal_constants(k)
    lam=np.clip((jc/a)*r/np.sqrt(tau2*n),0.,1.)
    return lam*lam/(2*n)


def select_plugin(traces, score_tolerance=None):
    """Select from a single KxN trace matrix with certified score error <= eta.

    Default eta=N^-2 vanishes as required by consistency. Returned intervals
    enclose exact robust scores in exact arithmetic. Floating-point enclosure
    is not formally certified. Lowest index resolves ties deterministically.
    """
    x=np.asarray(traces,dtype=float)
    if x.ndim!=2:raise ValueError('one KxN matrix required')
    eps=float(plugin_radius(x));n=x.shape[-1]
    eta=1/(n*n) if score_tolerance is None else float(score_tolerance)
    if not np.isfinite(eta) or eta<=0:raise ValueError('positive finite score tolerance required')
    bounds=np.array([robust_mean_certificate(row,eps,atol=eta) for row in x])
    choice=int(np.argmax(bounds[:,1]))
    return dict(design_index=choice,radius=eps,score_tolerance=eta,score_bounds=bounds)
