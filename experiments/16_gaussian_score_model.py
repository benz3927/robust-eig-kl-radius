"""Exploratory. Exact quadrature for the exchangeable Gaussian score model.
mu_k iid N(0,tau^2); X_k = mu_k + s_k Z_k, s_k = sigma_k/sqrt(N); pick argmax X_k - lam*s_k.
V(lam) = E[mu_selected] = sum_k int w_k x f_k(x) prod_{l!=k} F_l(x - lam s_k + lam s_l) dx."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import minimize_scalar
def V(lam,s,tau=1.0,n=20001):
    v=np.sqrt(tau**2+s**2); w=tau**2/v**2; tot=0.0
    for k in range(len(s)):
        x=np.linspace(-12*v[k],12*v[k],n); f=norm.pdf(x,scale=v[k]); P=np.ones_like(x)
        for l in range(len(s)):
            if l!=k: P*=norm.cdf(x-lam*s[k]+lam*s[l],scale=v[l])
        tot+=np.trapezoid(w[k]*x*f*P,x)
    return tot
def Emax(K,tau=1.0):
    x=np.linspace(-12,12,40001); return np.trapezoid(x*K*norm.pdf(x)*norm.cdf(x)**(K-1),x)*tau
for K in [2,3,10,30]:
    sig=np.linspace(0.5,2.0,K)
    print(f"K={K}")
    for N in [1,4,16,64,256,1024]:
        s=sig/np.sqrt(N); v0=V(0,s); d=(V(1e-3,s)-V(-1e-3,s))/2e-3
        r=minimize_scalar(lambda l:-V(l,s),bounds=(0,3),method='bounded',options={'xatol':1e-5})
        reg0=Emax(K)-v0; gain=-r.fun-v0
        fixed={e:V(np.sqrt(2*e*N),s)-v0 for e in [0.01,0.05,0.2]}
        print(f"  N={N:5d} regret0={reg0:.5f} V'(0)={d:+.2e} lam*={r.x:.4f} eps*={r.x**2/(2*N):.2e} gain*={gain:.2e} rel={gain/reg0:.3%} fixed-gain: "+" ".join(f"{e}:{g:+.1e}" for e,g in fixed.items()))
