"""Exploratory. Checks the asymptotic constants of Prop 10 against exact quadrature.
lam* ~ (A/2B) N^-1/2, eps* ~ A^2/(8 B^2 N^2), gain ~ A^2/(4 B N^2), regret0 ~ a0 (K-1) sum sigma^2 / (2 tau N)."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import minimize_scalar
def V(lam,s,tau=1.0,b=None,n=20001):
    v=np.sqrt(tau**2+s**2); w=tau**2/v**2; tot=0.0; b=np.zeros_like(s) if b is None else b
    for k in range(len(s)):
        x=np.linspace(-12*v[k],12*v[k],n); f=norm.pdf(x,scale=v[k]); P=np.ones_like(x)
        for l in range(len(s)):
            if l!=k: P*=norm.cdf(x+b[k]-b[l]-lam*s[k]+lam*s[l],scale=v[l])
        tot+=np.trapezoid(w[k]*x*f*P,x)
    return tot
z=np.linspace(-12,12,200001)
def consts(K):
    a0=np.trapezoid(norm.pdf(z)**2*norm.cdf(z)**(K-2),z); J=np.trapezoid(z*norm.pdf(z)**2*norm.cdf(z)**(K-2),z); return a0,J
def AB(sig,tau=1.0):
    K=len(sig);a0,J=consts(K);D=sig[:,None]-sig[None,:];S=sig[:,None]+sig[None,:];iu=np.triu_indices(K,1)
    return J*np.sum(D[iu]**2*S[iu])/tau**2, a0*np.sum(D[iu]**2)/(2*tau), a0
def Emax(K):return np.trapezoid(z*K*norm.pdf(z)*norm.cdf(z)**(K-1),z)
if __name__=="__main__":
    for K in [3,10,30]:
        sig=np.linspace(.5,2,K);A,B,a0=AB(sig)
        print(f"K={K} A={A:.5f} B={B:.5f}")
        for N in [64,256,1024,4096]:
            s=sig/np.sqrt(N);v0=V(0,s);r=minimize_scalar(lambda l:-V(l,s),bounds=(0,3),method='bounded',options={'xatol':1e-7})
            print(f"  N={N:5d} lam* exact {r.x:.5f} formula {A/(2*B)/np.sqrt(N):.5f} | gain exact {-r.fun-v0:.3e} formula {A*A/(4*B*N*N):.3e} | regret0 exact {Emax(K)-v0:.3e} formula {a0*(K-1)*np.sum(sig**2)/(2*N):.3e}")
    print("Bias check (K=10,N=64): bias b_k independent of mu. cost formula a0/2*sum(lam u D - db)^2")
    K=10;sig=np.linspace(.5,2,K);N=64;s=sig/8;rng=np.random.default_rng(0);a0,_=consts(K);iu=np.triu_indices(K,1);D=(s[:,None]-s[None,:])[iu]
    for name,b in [("b=0.5*s (proportional to spread)",0.5*s),("b random, sd 0.05",rng.normal(0,.05,K)),("b=0.3*s+random",0.3*s+rng.normal(0,.03,K))]:
        db=(b[:,None]-b[None,:])[iu];r=minimize_scalar(lambda l:-V(l,s,b=b),bounds=(-2,3),method='bounded',options={'xatol':1e-7})
        lam_f=np.sum(D*db)/np.sum(D*D)
        print(f"  {name:34s} lam* exact {r.x:+.4f} formula {lam_f:+.4f} | gain over zero exact {-r.fun-V(0,s,b=b):.3e} formula {a0/2*np.sum(D*db)**2/np.sum(D*D):.3e}")
