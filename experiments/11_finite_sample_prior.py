"""Finite-sample Gaussian-prior calibration: pivotal identity and coverage.

Run: python experiments/11_finite_sample_prior.py
Coverage here measures the KL-containment event directly, rather than the often
much more conservative EIG lower-bound event. Fresh calibration per dataset.
Known failure mode: a non-Gaussian true prior need not be covered.
"""
import csv
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2, beta
from _common import RESULTS
from src.finite_sample import (gaussian_kl_pivot, gaussian_radius_conservative,
                               gaussian_radius_rank)

SEED, REPS, B, ALPHA = 20261128, 20000, 999, 0.05
rng = np.random.default_rng(SEED)

# Independent algebra check from raw data, for several location/scale parameters.
for n in [2, 5, 10, 30]:
    for mu, sigma in [(0., 1.), (3., 2.), (-4., .2)]:
        data = rng.normal(mu, sigma, (300, n))
        means, vars_mle = data.mean(axis=1), data.var(axis=1)
        direct = .5*(np.log(vars_mle/sigma**2) + (sigma**2+(means-mu)**2)/vars_mle - 1)
        z = np.sqrt(n)*(means-mu)/sigma
        v = n*vars_mle/sigma**2
        np.testing.assert_allclose(gaussian_kl_pivot(n,z,v),direct,rtol=2e-12,atol=2e-12)

# Independent rank API check; invalid inputs must fail.
r = gaussian_radius_rank(10, draws=B, rng=123)
assert r.rank == 950 and r.marginal_coverage == .95
for kwargs in [dict(n=1),dict(n=10,alpha=0),dict(n=10,draws=1)]:
    try: gaussian_radius_rank(**kwargs)
    except ValueError: pass
    else: raise AssertionError(kwargs)
print('Raw-data pivotal identity and API checks passed.',flush=True)

rows=[]
for n in [2, 3, 5, 10, 30, 100, 300]:
    actual = gaussian_kl_pivot(n,rng.normal(size=REPS),rng.chisquare(n-1,size=REPS))
    conservative = gaussian_radius_conservative(n,ALPHA)
    # Fresh independent calibration sets, in batches to limit RAM.
    rank_radii=[]
    for start in range(0,REPS,100):
        size=min(100,REPS-start)
        c=gaussian_kl_pivot(n,rng.normal(size=(size,B)),rng.chisquare(n-1,size=(size,B)))
        rank_radii.extend(np.partition(c,r.rank-1,axis=1)[:,r.rank-1])
    rank_radii=np.asarray(rank_radii)
    for name,rad in [('asymptotic',chi2.ppf(1-ALPHA,2)/(2*n)),
                     ('conservative',conservative),('rank',rank_radii)]:
        hits=int(np.sum(actual<=rad)); cov=hits/REPS
        lo=0. if hits==0 else beta.ppf(.025,hits,REPS-hits+1)
        hi=1. if hits==REPS else beta.ppf(.975,hits+1,REPS-hits)
        rows.append([n,name,float(np.median(rad)),cov,lo,hi])
        print(f'n={n:3} {name:12} radius(median)={float(np.median(rad)):.6g} coverage={cov:.4f} MC95%=[{lo:.4f},{hi:.4f}]',flush=True)
    # Check the deterministic endpoint maximization on its defining rectangle.
    tail=ALPHA/3; u=chi2.ppf(1-tail,1); vl,vh=chi2.ppf([tail,1-tail],n-1)
    vals=gaussian_kl_pivot(n,np.sqrt(u),np.linspace(vl,vh,1001))
    assert vals.max()<=conservative+1e-10

# Negative control: uniform prior fitted by a Gaussian violates the theorem.
# q=Uniform(-sqrt(3),sqrt(3)), mean 0, variance 1, entropy log(2sqrt(3)).
miss_n, miss_reps = 300, 5000
obs = rng.uniform(-np.sqrt(3),np.sqrt(3),(miss_reps,miss_n))
means, variances = obs.mean(axis=1), obs.var(axis=1)
kl_uniform = .5*np.log(2*np.pi*variances)+(1+means**2)/(2*variances)-np.log(2*np.sqrt(3))
miss_hits=0
for start in range(0,miss_reps,100):
    size=min(100,miss_reps-start)
    c=gaussian_kl_pivot(miss_n,rng.normal(size=(size,B)),rng.chisquare(miss_n-1,size=(size,B)))
    radii=np.partition(c,r.rank-1,axis=1)[:,r.rank-1]
    miss_hits+=int(np.sum(kl_uniform[start:start+size]<=radii))
with open(f'{RESULTS}/11_misspecification.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['true_prior','n','repetitions','coverage']);w.writerow(['uniform',miss_n,miss_reps,miss_hits/miss_reps])
print(f'Negative control (true prior uniform, fitted Gaussian): coverage={miss_hits/miss_reps:.4f}; NO guarantee claimed.',flush=True)

with open(f'{RESULTS}/11_finite_sample_prior.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','method','median_radius','coverage','mc95_lo','mc95_hi']);w.writerows(rows)
fig,axes=plt.subplots(1,2,figsize=(10,4))
for name in ['asymptotic','conservative','rank']:
    s=[r for r in rows if r[1]==name];x=np.array([r[0] for r in s]);y=np.array([r[3] for r in s])
    axes[0].errorbar(x,y,yerr=[y-np.array([r[4] for r in s]),np.array([r[5] for r in s])-y],fmt='o-',label=name,capsize=2)
    axes[1].loglog(x,[r[2] for r in s],'o-',label=name)
axes[0].axhline(.95,color='black',ls=':');axes[0].set_xscale('log');axes[0].set_ylim(.15,1.005)
axes[0].set_ylabel('P(true Gaussian prior lies in KL ball)');axes[1].set_ylabel('radius (median for rank method)')
for ax in axes:ax.set_xlabel('real prior observations n');ax.legend(fontsize=8)
fig.tight_layout();fig.savefig(f'{RESULTS}/11_finite_sample_prior.png',dpi=160);plt.close(fig)
print('All checks passed. Numerical evidence supports, but does not prove, coverage.')
