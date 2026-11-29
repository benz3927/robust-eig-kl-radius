"""Real simulated EIG scores on the local class. usage: run18.py SEED INST N lam0[,lam0...] [fixed eps,...]"""
import sys,numpy as np,time,json
import pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from src.q01_selection import robust_mean_batch
import local_class_18 as L
SEED=int(sys.argv[1]);INST=int(sys.argv[2]);N=int(sys.argv[3]);lams=[float(x) for x in sys.argv[4].split(',')];fx=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else []
rng=np.random.default_rng(SEED+N);eps={f'rule lam0={l}':l*l/(2*N) for l in lams};eps.update({f'fixed {e}':e for e in fx});names=list(eps)
s1={n:0. for n in names};s2={n:0. for n in names};v0=0.;reg=0.;cnt=0;t0=time.time();cross={}
for mu,tr in L.simulate(N,INST,rng,chunk=2000):
    pick=lambda sc:np.take_along_axis(mu,sc.argmax(1)[:,None],1)[:,0]
    z=pick(tr.mean(-1));v0+=(z-L.MU0).sum();reg+=(mu.max(1)-z).sum();cnt+=len(mu);vals={}
    for n in names:
        vals[n]=pick(robust_mean_batch(tr,eps[n]));d=vals[n]-z;s1[n]+=d.sum();s2[n]+=(d*d).sum()
    r=names[0]
    for n in names[1:]:
        d=vals[r]-vals[n];c=cross.setdefault(n,[0.,0.]);c[0]+=d.sum();c[1]+=(d*d).sum()
out={'seed':SEED,'N':N,'inst':cnt,'K':L.K,'N2':L.N2,'cost_per_design':N*L.N2*(L.T+1),'zero_regret':reg/cnt,'sqrtN_zero_value':np.sqrt(N)*v0/cnt,'rules':{}}
for n in names:
    m=s1[n]/cnt;se=np.sqrt((s2[n]/cnt-m*m)/cnt);out['rules'][n]={'eps':eps[n],'gain_vs_zero':m,'se':se,'z':m/se}
for n,c in cross.items():
    m=c[0]/cnt;se=np.sqrt((c[1]/cnt-m*m)/cnt);out['rules'][n]['first_rule_minus_this']={'gain':m,'se':se,'z':m/se}
out['seconds']=time.time()-t0;print(json.dumps(out,indent=1))
