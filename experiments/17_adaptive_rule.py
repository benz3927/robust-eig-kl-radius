"""Exploratory, model level. Plug-in radius rule from Prop 10 with ESTIMATED spreads and tau.
Rule (fixed before this run): tau2_hat = max(var_k(Xbar) - mean_k(sighat^2)/N, 1e-12);
lam_hat = min(1, (J_K/a0_K) * Rhat / (tau_hat*sqrt(N))), Rhat = sum D^2 S / sum D^2 over pairs of sighat;
eps_hat = lam_hat^2/(2N); score = Xbar_k - lam_hat*sighat_k/sqrt(N)."""
import numpy as np,sys
from importlib import import_module as _im
consts,AB=(lambda m:(m.consts,m.AB))(_im("17_rates"))
# from rates import consts,AB
K=10;sig=np.linspace(.5,2,K);a0,J=consts(K);iu=np.triu_indices(K,1);REPS=4_000_000;CH=200_000
def Rstat(sh):
    D=(sh[:,:,None]-sh[:,None,:])[:,iu[0],iu[1]];S=(sh[:,:,None]+sh[:,None,:])[:,iu[0],iu[1]];return (D*D*S).sum(1)/(D*D).sum(1)
def run(tau,N,skew,rng):
    A,B,_=AB(sig,tau);lam_or=min(A/(2*B)/np.sqrt(N),3);names=['oracle-lam,true sd','oracle-lam,est sd','ADAPTIVE','fixed .01','fixed .05','fixed .2'];acc={n:[0.,0.] for n in names};reg=0.;le=[]
    reps=REPS if not skew else 600_000;ch=CH if not skew else 20_000
    for _ in range(reps//ch):
        mu=rng.normal(0,tau,(ch,K))
        if skew:
            g=(rng.gamma(4.,1.,(ch,K,N))-4.)/2.;x=mu[...,None]+sig[None,:,None]*g;xb=x.mean(-1);sh=x.std(-1,ddof=1)
        else:
            xb=mu+sig/np.sqrt(N)*rng.normal(size=(ch,K));sh=sig*np.sqrt(rng.chisquare(N-1,(ch,K))/(N-1))
        pick=lambda sc:np.take_along_axis(mu,sc.argmax(1)[:,None],1)[:,0]
        v0=pick(xb);reg+=(mu.max(1)-v0).sum()
        t2=np.maximum(xb.var(1,ddof=1)-(sh**2).mean(1)/N,1e-12);lh=np.minimum(1.,(J/a0)*Rstat(sh)/np.sqrt(t2*N));le.append(np.median(lh**2/(2*N)))
        sc={'oracle-lam,true sd':xb-lam_or*sig/np.sqrt(N),'oracle-lam,est sd':xb-lam_or*sh/np.sqrt(N),'ADAPTIVE':xb-lh[:,None]*sh/np.sqrt(N)}
        for e in (.01,.05,.2):sc[f'fixed {str(e)[1:]}']=xb-np.sqrt(2*e)*sh
        for n in names:
            d=pick(sc[n])-v0;acc[n][0]+=d.sum();acc[n][1]+=(d*d).sum()
    out=f"tau={tau} N={N:3d} {'skewed' if skew else 'gauss '} regret0={reg/reps:.5f} oracle eps={lam_or**2/(2*N):.1e} median eps_hat={np.median(le):.1e} | "
    for n in names:
        m=acc[n][0]/reps;se=np.sqrt(acc[n][1]/reps-m*m)/np.sqrt(reps);out+=f"{n}: {100*m/(reg/reps):+.2f}% (z={m/se:+.1f})  "
    print(out,flush=True)
rng=np.random.default_rng(20261203)
print("gain over zero radius, as % of zero-radius regret; K=10")
for tau in (0.5,1.0,2.0):
    for N in (8,16,64,256):run(tau,N,False,rng)
for N in (16,64):run(1.0,N,True,rng)
