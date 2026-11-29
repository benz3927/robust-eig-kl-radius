"""Local class for Theorem 11: K channel types with EQUAL base EIG mu0 and DIFFERENT score spread.
Instance: design k has EIG mu0 + t_k, t_k iid N(0, tau0^2/N), independent of type.
Scores use real simulated (theta, y) and the evidence by enumeration of the 4 prior states (no inner-sample bias)."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import minimize_scalar
T=8;N2=10
def types():
    def part(groups):   # states in the same group share one outcome distribution (point mass on the group outcome)
        M=np.zeros((T,4))
        for st,o in enumerate(groups):M[st,o]=1
        return M
    def rest(k):        # first k states get own outcomes 0..k-1; the others spread evenly over the remaining outcomes
        M=np.zeros((T,4))
        for st in range(T):
            if st<k:M[st,st]=1
            else:M[st,k:]=1/(4-k)
        return M
    return np.stack([part([0,0,0,0,1,1,1,1]),part([0,0,1,1,2,2,3,3]),part([0,1,1,1,1,1,1,1]),part([0,1,2,3,3,3,3,3]),
                     rest(1),rest(2),rest(3),part([0,0,0,1,1,1,2,3])])
def chan(P,v):  # v: (...,K) -> (...,K,4,4)
    return v[...,None,None]*P+(1-v[...,None,None])*0.25
def eig(a): return np.mean(np.sum(a*np.log(a/a.mean(axis=-2,keepdims=True)),axis=-1),axis=-1)
def term_sd(a):
    r=np.log(a/a.mean(axis=-2,keepdims=True));d=np.sum(a*r,-1);within=np.sum(a*(r-d[...,None])**2,-1)
    return np.sqrt(d.var(-1)+within.mean(-1)/N2)
P=types();K=len(P);VG=np.linspace(0.02,0.98,4001)
EG=np.stack([eig(chan(P,np.full(K,v))) for v in VG],1)   # (K, grid), increasing in v
def v_of_mu(mu):  # mu (...,K)
    return np.stack([np.interp(mu[...,k],EG[k],VG) for k in range(K)],-1)
MU0=0.12
SIG=term_sd(chan(P,v_of_mu(np.full(K,MU0))))
TAU0=float(np.median(SIG))
def VGauss(lam,s=SIG,tau=TAU0,n=20001):
    v=np.sqrt(tau**2+s**2); w=tau**2/v**2; tot=0.0
    for k in range(len(s)):
        x=np.linspace(-12*v[k],12*v[k],n); f=norm.pdf(x,scale=v[k]); Pp=np.ones_like(x)
        for l in range(len(s)):
            if l!=k: Pp*=norm.cdf(x-lam*s[k]+lam*s[l],scale=v[l])
        tot+=np.trapezoid(w[k]*x*f*Pp,x)
    return tot
def lam_star():
    r=minimize_scalar(lambda l:-VGauss(l),bounds=(0,4),method='bounded',options={'xatol':1e-6});return r.x
def simulate(N,inst,rng,chunk=5000):
    """returns true mu (inst,K) and per-outer-sample score traces summary: we return traces (inst,K,N) in chunks via generator"""
    for _ in range(inst//chunk):
        t=rng.normal(0,TAU0/np.sqrt(N),(chunk,K));mu=MU0+t;a=chan(P,v_of_mu(mu))      # (chunk,K,4,4)
        th=rng.integers(T,size=(chunk,K,N));rows=np.take_along_axis(a,th[...,None],axis=2) # (chunk,K,N,4)
        cnt=rng.multinomial(N2,rows/rows.sum(-1,keepdims=True))                           # (chunk,K,N,4)
        lr=np.log(a/a.mean(2,keepdims=True));lrr=np.take_along_axis(lr,th[...,None],axis=2)
        yield mu,(cnt*lrr).sum(-1)/N2
if __name__=="__main__":
    print("K",K,"mu0",MU0,"reachable EIG range per type:",np.round(EG[:,0],3),np.round(EG[:,-1],3))
    print("term sd per type",np.round(SIG,3),"tau0",round(TAU0,3));ls=lam_star()
    print("Gaussian-limit values: V(0)=%.5f  lam*=%.3f V(lam*)=%.5f  gain %.2f%% of limit regret"%(VGauss(0),ls,VGauss(ls),100*(VGauss(ls)-VGauss(0))/(TAU0*1.4236-VGauss(0))))
