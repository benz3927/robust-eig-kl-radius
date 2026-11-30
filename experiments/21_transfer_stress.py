"""Exploratory transfer test; no tuning, no confirmation claim, no extra seeds."""
from pathlib import Path
import concurrent.futures as cf
import datetime,hashlib,json,math,subprocess,sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.q01_selection import robust_mean_batch
from src.radius_rules import plugin_radius
from src.validation_guard import guarded_choice
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/21_transfer_stress'
K=8;T=8;N2=4;MODELS=24;REPS=60
FAMILIES=['categorical_random','periodic_random','periodic_near_ties']
FILES=['research/q01_broader_method_plan.md','experiments/21_transfer_stress.py','src/validation_guard.py','src/radius_rules.py','src/q01_selection.py']
def hashes():return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in FILES}
def save(p,o):p.write_text(json.dumps(o,indent=2,allow_nan=False)+'\n')
def periodic_truth(a,phi,grid):
 y=np.arange(grid)*2*np.pi/grid
 f=1+a[...,None]*np.cos(y-phi[...,None])
 return np.mean(f*np.log(f/f.mean(axis=1,keepdims=True)),axis=(1,2))
def categorical(rng,n):
 v=rng.uniform(.1,.9,(K,1,1));ch=v*rng.dirichlet(np.full(4,.7),size=(K,T))+(1-v)/4
 lr=np.log(ch/ch.mean(axis=1,keepdims=True))
 truth=(ch*lr).sum(-1).mean(-1)
 th=rng.integers(T,size=(REPS,K,n));k=np.arange(K)[None,:,None]
 rows=ch[k,th]
 u=rng.random((REPS,K,n,N2))
 y=(u[...,None]>rows.cumsum(-1)[...,None,:]).sum(-1).clip(max=3)
 traces=lr[k[...,None],th[...,None],y].mean(-1)
 return truth,traces,2*np.log(37),0.
def periodic(rng,n,near):
 if near:
  base=rng.uniform(-np.pi,np.pi,size=(1,T));phi=base+rng.normal(0,.25,size=(K,T))
  a=np.clip(rng.normal(.65,.035,size=(K,1))+rng.normal(0,.02,size=(K,T)),.1,.9)
 else:
  phi=rng.uniform(-np.pi,np.pi,(K,T));a=np.clip(rng.uniform(.15,.85,(K,1))+rng.normal(0,.04,(K,T)),.05,.9)
 truth=periodic_truth(a,phi,4096);err=float(np.max(np.abs(truth-periodic_truth(a,phi,2048))))
 assert err<1e-10
 th=rng.integers(T,size=(REPS,K,n,N2));k=np.arange(K)[None,:,None,None]
 aa=a[k,th];pp=phi[k,th]
 y=rng.uniform(-np.pi,np.pi,size=th.shape);accepted=rng.random(th.shape)<(1+aa*np.cos(y-pp))/2
 while not accepted.all():
  ix=~accepted;trial=rng.uniform(-np.pi,np.pi,size=int(ix.sum()));y[ix]=trial
  accepted[ix]=rng.random(len(trial))<(1+aa[ix]*np.cos(trial-pp[ix]))/2
 c=(a*np.cos(phi)).mean(1)[None,:,None,None];s=(a*np.sin(phi)).mean(1)[None,:,None,None]
 own=1+aa*np.cos(y-pp);evidence=1+c*np.cos(y)+s*np.sin(y)
 traces=np.log(own/evidence).mean(-1)
 return truth,traces,2*np.log(19),err

def cell(fi,bi):
 family=FAMILIES[fi];n=[120,480][bi];models=[]
 for mi in range(MODELS):
  rng=np.random.default_rng(np.random.SeedSequence([20261213,21,fi,bi,mi]))
  truth,traces,R,err=categorical(rng,n) if fi==0 else periodic(rng,n,fi==2)
  mean=traces.mean(-1);zero=mean.argmax(-1)
  eps=plugin_radius(traces);plugin=robust_mean_batch(traces,eps[:,None]).argmax(-1)
  guard=guarded_choice(traces,plugin,R)
  picks={'zero':zero,'schedule':robust_mean_batch(traces,1/(2*n)).argmax(-1),'plugin':plugin,'guarded_plugin':guard['choice']}
  for e in [.01,.05,.2]:picks[f'fixed {e}']=robust_mean_batch(traces,e).argmax(-1)
  zv=truth[zero]
  metrics={name:dict(gain_vs_zero=float(np.mean(truth[idx]-zv)),regret=float(np.mean(truth.max()-truth[idx])),switch_rate=float(np.mean(idx!=zero)),positive_changes=int(np.sum(truth[idx]>zv)),negative_changes=int(np.sum(truth[idx]<zv))) for name,idx in picks.items()}
  models.append(dict(model_index=mi,truth=truth.tolist(),truth_quadrature_error=err,known_score_range=R,guard_margin=float(guard['margin']),guard_switches=int(np.sum(guard['switched'])),radius_mean=float(eps.mean()),metrics=metrics))
  if (mi+1)%8==0:print(f'{family} N={n}: {mi+1}/{MODELS} models',flush=True)
 summary={}
 for name in models[0]['metrics']:
  g=np.array([m['metrics'][name]['gain_vs_zero'] for m in models]);se=float(g.std(ddof=1)/np.sqrt(MODELS));mg=float(g.mean())
  summary[name]=dict(gain_vs_zero=mg,cluster_se=se,normal95=[mg-1.96*se,mg+1.96*se],regret=float(np.mean([m['metrics'][name]['regret'] for m in models])),switch_rate=float(np.mean([m['metrics'][name]['switch_rate'] for m in models])))
 result=dict(family=family,N=n,models=MODELS,reps_per_model=REPS,N2=N2,reference_protocol_evaluations=K*n*N2*(T+1),summary=summary,per_model=models)
 save(OUT/f'{family}_{n}.json',result);return result
if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 manifest=dict(status='running',started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_sha256=hashes(),seed=20261213,scope='exploratory transfer test, not confirmation')
 with (OUT/'manifest.json').open('x') as f:json.dump(manifest,f,indent=2)
 try:
  with cf.ThreadPoolExecutor(max_workers=4) as pool:
   futures=[pool.submit(cell,fi,bi) for fi in range(3) for bi in range(2)]
   results=[f.result() for f in futures]
  assert hashes()==manifest['source_sha256']
  save(OUT/'summary.json',dict(scope=manifest['scope'],cells=[{k:v for k,v in r.items() if k!='per_model'} for r in results]))
  manifest.update(status='completed',finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),output_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.glob('*.json') if p.name!='manifest.json'})
  save(OUT/'manifest.json',manifest);print('EXPLORATORY TRANSFER TEST COMPLETE',flush=True)
 except BaseException as e:
  manifest.update(status='failed',error=repr(e));save(OUT/'manifest.json',manifest);raise
