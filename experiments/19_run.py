"""Exp 19: per-instance data-driven radius on real simulated EIG scores (class of Exp 18, with a difficulty scale).
usage: 19_run.py SEED INST N TAUSCALE
Rule (unchanged from Exp 17, experiments/17_adaptive_rule.py):
  tau2_hat = max(var_k(score_k) - mean_k(sd_hat_k^2)/N, 1e-12)
  lam_hat  = min(1, (J_K/a_K) * R_hat / sqrt(tau2_hat*N)),  R_hat = sum D^2 S / sum D^2 over pairs of sd_hat
  eps_hat  = lam_hat^2/(2N)      (one radius per instance, from the scores only)"""
import sys,json,time,pathlib,numpy as np
from scipy.stats import norm
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from src.q01_selection import robust_mean_batch
import local_class_18 as L
SEED=int(sys.argv[1]);INST=int(sys.argv[2]);N=int(sys.argv[3]);SC=float(sys.argv[4])
L.TAU0=L.TAU0*SC;K=L.K;z=np.linspace(-12,12,200001)
a0=np.trapezoid(norm.pdf(z)**2*norm.cdf(z)**(K-2),z);J=np.trapezoid(z*norm.pdf(z)**2*norm.cdf(z)**(K-2),z);iu=np.triu_indices(K,1)
rng=np.random.default_rng(SEED+N+int(1000*SC));comps={'schedule 1/(2N)':1/(2*N),'fixed 0.01':.01,'fixed 0.05':.05,'fixed 0.2':.2}
acc={n:[0.,0.] for n in ['zero']+list(comps)};reg=0.;cnt=0;lams=[];t0=time.time()
for mu,tr in L.simulate(N,INST,rng,chunk=2000):
    pick=lambda sc:np.take_along_axis(mu,sc.argmax(1)[:,None],1)[:,0]
    xb=tr.mean(-1);sh=tr.std(-1,ddof=1);D=(sh[:,:,None]-sh[:,None,:])[:,iu[0],iu[1]];S=(sh[:,:,None]+sh[:,None,:])[:,iu[0],iu[1]]
    R=(D*D*S).sum(1)/(D*D).sum(1);t2=np.maximum(xb.var(1,ddof=1)-(sh**2).mean(1)/N,1e-12)
    lam=np.minimum(1.,(J/a0)*R/np.sqrt(t2*N));lams.append(lam);eps=lam**2/(2*N)
    v=pick(robust_mean_batch(tr,eps[:,None]));v0=pick(xb);reg+=(mu.max(1)-v0).sum();cnt+=len(mu)
    d=v-v0;acc['zero'][0]+=d.sum();acc['zero'][1]+=(d*d).sum()
    for n,e in comps.items():
        d=v-pick(robust_mean_batch(tr,e));acc[n][0]+=d.sum();acc[n][1]+=(d*d).sum()
lams=np.concatenate(lams);out={'seed':SEED,'N':N,'tau_scale':SC,'inst':cnt,'zero_regret':reg/cnt,'lam_hat_mean':float(lams.mean()),'lam_hat_share_at_cap':float((lams>=1).mean()),'rule_minus':{}}
for n,(s1,s2) in acc.items():
    m=s1/cnt;se=np.sqrt((s2/cnt-m*m)/cnt);out['rule_minus'][n]={'gain':m,'se':se,'z':m/se}
out['seconds']=time.time()-t0;print(json.dumps(out,indent=1))
