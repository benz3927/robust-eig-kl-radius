"""EXPLORATORY (not a confirmation). Does the K>=3 winner's-curse effect show up with real NMC scores?
Random exchangeable class: K designs, each a random 4-state x 4-outcome channel. Seed fixed."""
import sys,numpy as np
import pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from src.q01_selection import robust_mean_batch,channel_eig,channel_traces
K=int(sys.argv[1]);INST=300;REPS=400;rng=np.random.default_rng(20261202+K)
settings=[(30,5),(60,5),(120,11),(240,23)]
rules=[('zero',lambda N:0.0)]+[(f'fixed {e}',lambda N,e=e:e) for e in (0.01,0.05,0.2)]+[(f'c/N^2 c={c}',lambda N,c=c:c/N**2) for c in (2,8,32,128)]+[(f'z2/2N z={z}',lambda N,z=z:z*z/(2*N)) for z in (0.25,0.5,1.0)]
for N,M in settings:
    gains={r:[] for r,_ in rules};reg0=[]
    for i in range(INST):
        v=rng.uniform(0.2,0.9,size=(K,1,1));base=rng.dirichlet(np.ones(4)*0.7,size=(K,4))
        ch=v*base+(1-v)*0.25;ch=np.clip(ch,1e-3,None);ch/=ch.sum(-1,keepdims=True)
        true=channel_eig(ch);u,l,cost=channel_traces(ch,N,M,n2=10,reps=REPS,rng=rng)
        base_val=None
        for name,f in rules:
            e=f(N);sc=u.mean(-1) if e==0 else robust_mean_batch(u,e)
            val=true[np.argmax(sc,axis=1)].mean()
            if name=='zero':base_val=val;reg0.append(true.max()-val)
            gains[name].append(val-base_val)
    print(f"K={K} N={N} M={M} cost={cost} zero-radius regret={np.mean(reg0):.5f}")
    for name,_ in rules[1:]:
        g=np.array(gains[name]);print(f"   {name:16s} gain vs zero {g.mean():+.6f}  se {g.std(ddof=1)/np.sqrt(INST):.6f}  z={g.mean()/(g.std(ddof=1)/np.sqrt(INST)):+.1f}")
