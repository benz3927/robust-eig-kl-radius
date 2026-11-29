"""Check the explicitly charged likelihood-oracle protocol against cached scores.

Deterministic small example; no Exp 20 instances or evaluation seeds are reused.
This establishes algebraic equivalence, not measured work in the cached runner.
"""
from pathlib import Path
import sys,json
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'experiments'))
import local_class_18 as L
v=np.linspace(.1,.8,L.K);a=L.chan(L.P,v)
# Fixed theta and outcome lists, chosen without random sampling.
th=np.tile(np.array([0,3,7]),(L.K,1));y=np.tile(np.arange(10)%4,(L.K,3,1))
calls=0;result=np.empty((L.K,3))
for k in range(L.K):
 for i in range(3):
  terms=[]
  for outcome in y[k,i]:
   own=a[k,th[k,i],outcome];calls+=1
   evidence=0.
   for theta in range(L.T):evidence+=a[k,theta,outcome]/L.T;calls+=1
   terms.append(np.log(own/evidence))
  result[k,i]=np.mean(terms)
evidence=a.mean(axis=1);cached=np.empty_like(result)
for k in range(L.K):
 for i in range(3):cached[k,i]=np.log(a[k,th[k,i],y[k,i]]/evidence[k,y[k,i]]).mean()
expected=L.K*3*10*(L.T+1)
assert calls==expected
assert np.allclose(cached,result,rtol=0,atol=1e-14)
out={'explicit_oracle_calls':calls,'formula':expected,'max_cached_score_difference':float(np.max(np.abs(cached-result))),'interpretation':'Cached score is algebraically equivalent to the explicitly charged oracle algorithm; cached implementation itself avoids these repeated calls.'}
(Path(__file__).resolve().parents[1]/'results/20_fixed_class/cost_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
