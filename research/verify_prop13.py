"""Independent primal/dual certificates for the frozen empirical robust solver."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import minimize_scalar
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.q01_selection import robust_mean_batch
rng=np.random.default_rng(13002026)
checks=[]
for n in [8,240,480]:
    arrays=[rng.normal(size=n),rng.exponential(size=n),np.full(n,2.),np.r_[np.zeros(n-1),5.]]
    for i,x in enumerate(arrays):
        for e in [0.,1/(2*n),.01,.2]:
            got=float(robust_mean_batch(x,e))
            if e==0 or np.ptp(x)==0: lower=float(x.mean());upper=lower
            else:
                # Every positive lambda gives a rigorous dual lower bound in exact arithmetic.
                def objective(loglam):
                    lam=np.exp(loglam)
                    return -lam*(logsumexp(-x/lam)-np.log(n)+e)
                opt=minimize_scalar(lambda l:-objective(l),bounds=(-24,24),method='bounded',options={'xatol':1e-12})
                lower=max(float(x.min()),float(objective(opt.x)))
                upper=got
            assert lower<=got+1e-9,(n,i,e,lower,got)
            assert got<=float(x.mean())+1e-9
            assert got>=float(x.min())-1e-9
            assert got-lower<1e-8,(n,i,e,got-lower)
            checks.append(dict(n=n,array=i,eps=e,solver=got,dual_lower=lower,gap=got-lower))
result=dict(checks=len(checks),max_primal_dual_gap=max(c['gap'] for c in checks),global_R=float(np.log(1576)),scope='Numerical audit, not a proof for all possible inputs or floating-point arithmetic',details=checks)
p=Path(__file__).resolve().parents[1]/'results/20_fixed_class/proof_numerics.json'
p.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='details'},indent=2))
