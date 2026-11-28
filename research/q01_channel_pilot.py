import json,time,numpy as np
from scipy.optimize import brentq
from src.q01_selection import *
rng=np.random.default_rng(28941);records=[]
for case in range(36):
 raw=np.array([rng.dirichlet(np.full(4,c),size=6) for c in [.12,.35]])
 def mixed(j,s): return (1-s)/4+s*raw[j]
 def info(a): return channel_eig(a[None])[0]
 upper=min(info(mixed(0,1)),info(mixed(1,1)))
 target=min(.35,upper*.75);gap=.015 if case%2 else -.015
 a=np.stack([mixed(j,brentq(lambda x:info(mixed(j,x))-(target+(gap if j else 0)),0,1)) for j in range(2)])
 u,l,c=channel_traces(a,60,5,n2=10,reps=300,rng=case+98243)
 eps=capped_discrepancy_radius(u,l);truth=channel_eig(a)
 rates={}
 for name,e in [('zero',0),('rule',eps[:,None]),('fixed.01',.01),('fixed.05',.05),('fixed.2',.2)]:
  pick=robust_mean_batch(u,e).argmax(axis=-1);rates[name]=float(np.mean(pick==truth.argmax()))
 margin=min(rates['rule']-rates[x] for x in rates if x!='rule')
 records.append(dict(case=case,channels=a.tolist(),truth=truth.tolist(),rates=rates,median_eps=float(np.median(eps)),margin=margin))
 print(case,'eps',round(np.median(eps),4),'margin',round(margin,3),rates,flush=True)
json.dump(sorted(records,key=lambda x:-x['margin']),open('results/pilot/12_channel_search.json','w'),indent=2)
