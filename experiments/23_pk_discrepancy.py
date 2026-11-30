"""Exploratory PK transfer of the pre-existing discrepancy rule, after Exp 22."""
from pathlib import Path
import concurrent.futures as cf
import datetime,hashlib,json,sys
import numpy as np
from scipy.special import logsumexp
from numpy.polynomial.hermite import hermgauss
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.pharmacokinetic import prior,observation_parameters,logpdf,DESIGNS,LOG_MEAN,LOG_SD
from src.q01_selection import robust_mean_batch,capped_discrepancy_radius
from src.radius_rules import plugin_radius
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/23_pk_discrepancy'
FILES=['research/q01_pk_discrepancy_plan.md','experiments/23_pk_discrepancy.py','src/pharmacokinetic.py','src/radius_rules.py','src/q01_selection.py']
def save(p,o):p.write_text(json.dumps(o,indent=2,allow_nan=False)+'\n')
def hashes():return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in FILES}
def reference(order):
 z,w=hermgauss(order);w=w/np.sqrt(np.pi)
 indices=np.stack(np.meshgrid(*([np.arange(order)]*3),indexing='ij'),-1).reshape(-1,3)
 weights=w[indices].prod(-1);theta=np.exp(LOG_MEAN+np.sqrt(2)*LOG_SD*z[indices]);valid=theta[:,0]>theta[:,1]
 weights=weights[valid];theta=theta[valid];weights/=weights.sum();lw=np.log(weights)
 zy,wy=hermgauss(40);wy/=np.sqrt(np.pi);vals=[]
 for t in DESIGNS:
  mean,var=observation_parameters(theta,t);ys=mean[:,None]+np.sqrt(2*var[:,None])*zy
  own=logpdf(ys,mean[:,None],var[:,None]);predictive=np.empty(ys.size);flat=ys.ravel()
  for start in range(0,len(flat),192):
   yy=flat[start:start+192,None]
   predictive[start:start+192]=logsumexp(logpdf(yy,mean[None,:],var[None,:])+lw,axis=-1)
  vals.append(float(np.sum(weights[:,None]*wy*(own-predictive.reshape(ys.shape)))))
 print('reference order',order,'finished',flush=True)
 return vals

def block(bi,ri):
 n,m=[(80,32),(160,128)][bi];r=10;k=len(DESIGNS);n2=4
 rng=np.random.default_rng(np.random.SeedSequence([20261215,23,bi,ri]))
 u=np.empty((r,k,n));lower=np.empty_like(u);calls=0
 for j,t in enumerate(DESIGNS):
  theta=prior(rng,(r,n));mean,var=observation_parameters(theta,t)
  y=rng.normal(mean[...,None],np.sqrt(var[...,None]),size=(r,n,n2))
  own=logpdf(y,mean[...,None],var[...,None]);calls+=own.size
  inner=prior(rng,(r,m));im,iv=observation_parameters(inner,t)
  lp=logpdf(y[...,None],im[:,None,None,:],iv[:,None,None,:]);calls+=lp.size
  evidence=logsumexp(lp,axis=-1)-np.log(m)
  u[:,j]=(own-evidence).mean(-1)
  lower[:,j]=(own-(np.logaddexp(logsumexp(lp,axis=-1),own)-np.log(m+1))).mean(-1)
 expected=r*k*n*n2*(m+1);assert calls==expected
 picks={'zero':u.mean(-1).argmax(-1),'schedule':robust_mean_batch(u,1/(2*n)).argmax(-1),'plugin':robust_mean_batch(u,plugin_radius(u)[:,None]).argmax(-1)}
 disc_eps=capped_discrepancy_radius(u,lower)
 picks['discrepancy']=robust_mean_batch(u,disc_eps[:,None]).argmax(-1)
 for e in [.01,.05,.2]:picks[f'fixed {e}']=robust_mean_batch(u,e).argmax(-1)
 return dict(budget_index=bi,block=ri,picks={key:value.tolist() for key,value in picks.items()},likelihood_evaluations=calls,mean_radius=float(plugin_radius(u).mean()),discrepancy_radius_mean=float(disc_eps.mean()),upper_mean_by_design=u.mean(axis=(0,2)).tolist(),lower_mean_by_design=lower.mean(axis=(0,2)).tolist())
if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True);manifest=dict(status='running',started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),input_sha256=hashes(),assessment_reference_sha256=hashlib.sha256((ROOT/'results/22_pharmacokinetic_transfer/summary.json').read_bytes()).hexdigest(),seed=20261215,scope='exploratory application transfer')
 with (OUT/'manifest.json').open('x') as f:json.dump(manifest,f,indent=2)
 try:
  with cf.ThreadPoolExecutor(max_workers=4) as pool:
   saved_reference=json.loads((ROOT/'results/22_pharmacokinetic_transfer/summary.json').read_text())
   futures=[pool.submit(block,bi,ri) for bi in range(2) for ri in range(30)]
   blocks=[]
   for f in cf.as_completed(futures):
    b=f.result();blocks.append(b);save(OUT/f'block_{b["budget_index"]}_{b["block"]}.json',b)
    if len(blocks)%10==0:print('completed',len(blocks),'/60 blocks',flush=True)
   references={9:np.array(saved_reference['reference9']),13:np.array(saved_reference['reference13'])}
  assert hashes()==manifest['input_sha256']
  truth=references[13];results=[]
  for bi in range(2):
   bs=sorted([b for b in blocks if b['budget_index']==bi],key=lambda b:b['block']);picks={key:np.concatenate([b['picks'][key] for b in bs]) for key in bs[0]['picks']}
   n,m=[(80,32),(160,128)][bi];zero=truth[picks['zero']];metrics={}
   for key,p in picks.items():
    d=truth[p]-zero;se=float(d.std(ddof=1)/np.sqrt(len(d)));g=float(d.mean());old=references[9][p]-references[9][picks['zero']]
    metrics[key]=dict(gain_vs_zero=g,se=se,normal95=[g-1.96*se,g+1.96*se],regret=float(np.mean(truth.max()-truth[p])),correct_reference_best_rate=float(np.mean(p==truth.argmax())),switch_rate=float(np.mean(p!=picks['zero'])),reference9_gain=float(old.mean()),gain_reference_sensitivity=float(abs(g-old.mean())))
   paired={}
   for key in ['zero','schedule','plugin','fixed 0.01','fixed 0.05','fixed 0.2']:
    d=truth[picks['discrepancy']]-truth[picks[key]];g=float(d.mean());se=float(d.std(ddof=1)/np.sqrt(len(d)))
    paired[key]=dict(gain=g,se=se,normal95=[g-1.96*se,g+1.96*se])
   results.append(dict(N=n,M=m,N2=4,replicates=300,likelihood_evaluations_per_replicate=len(DESIGNS)*n*4*(m+1),summary=metrics,discrepancy_minus=paired,mean_radius=float(np.mean([b['mean_radius'] for b in bs])),discrepancy_radius_mean=float(np.mean([b['discrepancy_radius_mean'] for b in bs])),upper_bias_by_design=(np.mean([b['upper_mean_by_design'] for b in bs],axis=0)-truth).tolist(),lower_bias_by_design=(np.mean([b['lower_mean_by_design'] for b in bs],axis=0)-truth).tolist()))
  result=dict(scope='exploratory application transfer; quadrature differences are not rigorous error bounds',design_times=DESIGNS.tolist(),reference9=references[9].tolist(),reference13=truth.tolist(),max_reference_difference=float(np.max(np.abs(references[9]-truth))),same_best_reference=bool(references[9].argmax()==truth.argmax()),results=results)
  save(OUT/'summary.json',result);manifest.update(status='completed',finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),output_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.glob('*.json') if p.name!='manifest.json'});save(OUT/'manifest.json',manifest);print('EXPLORATORY APPLICATION TRANSFER COMPLETE',flush=True)
 except BaseException as e:manifest.update(status='failed',error=repr(e));save(OUT/'manifest.json',manifest);raise
