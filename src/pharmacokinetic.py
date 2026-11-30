"""Go & Isaac (2022), Appendix A.4, with Gaussian noises integrated analytically."""
import numpy as np
LOG_MEAN=np.array([.1,np.log(.1),np.log(20.)])
LOG_SD=np.sqrt(.05)
DESIGNS=np.array([.25,.5,1.,2.,3.,4.,6.,8.,10.,12.,16.,24.])


def prior(rng,shape):
    z=rng.normal(LOG_MEAN,LOG_SD,size=tuple(shape)+(3,))
    invalid=z[...,0]<=z[...,1]
    while np.any(invalid):
        z[invalid]=rng.normal(LOG_MEAN,LOG_SD,size=(int(invalid.sum()),3))
        invalid=z[...,0]<=z[...,1]
    return np.exp(z)


def observation_parameters(theta,t):
    theta=np.asarray(theta,float);ka,ke,v=np.moveaxis(theta,-1,0)
    gap=ka-ke
    # -(expm1(-gap*t))/gap has the continuous limit t.
    factor=np.divide(-np.expm1(-gap*t),gap,out=np.full_like(gap,float(t)),where=gap!=0)
    mean=400/v*ka*np.exp(-ke*t)*factor
    return mean,.01*mean*mean+.1


def logpdf(y,mean,var):
    return -.5*(np.log(2*np.pi*var)+(y-mean)**2/var)
