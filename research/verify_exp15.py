"""Verify the one completed Exp 15 run from saved data. Never resimulates.
Column names follow the CSVs on disk (written by experiments/15_confirmation.py); see second_execution in the manifest."""
from pathlib import Path
import csv,json,hashlib,ast,subprocess,sys
import numpy as np
from scipy.stats import norm
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.q01_selection import channel_eig
manifest=json.loads((ROOT/'results/15_run_manifest.json').read_text());assert manifest['status']=='completed'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
for p,h in manifest['input_sha256'].items():assert sha(p)==h,p
assert sha('experiments/15_independent_confirmation.py')==manifest['confirmation_script_sha256']
for p,h in manifest['results_sha256'].items():assert sha('results/'+p)==h,p
frozen=subprocess.check_output(['git','show',manifest['plan_commit']+':experiments/14_prospective_budget_range.py'],cwd=ROOT,text=True)
find=lambda t:next(x for x in ast.parse(t).body if isinstance(x,ast.FunctionDef) and x.name=='run_model')
assert ast.dump(find(frozen),include_attributes=False)==ast.dump(find((ROOT/'experiments/15_independent_confirmation.py').read_text()),include_attributes=False)
config=json.loads((ROOT/'research/q01_confirmation_plan.json').read_text());a=np.array(config['channels'])
rows=list(csv.DictReader(open(ROOT/'results/15_confirmation_cells.csv')));summary=list(csv.DictReader(open(ROOT/'results/15_confirmation_summary.csv')))
settings=[(60,5,20000),(120,11,10000),(240,23,10000)]
keys=[(float(r['multiplier']),int(r['N']),int(r['M'])) for r in rows]
assert len(keys)==len(set(keys))==9
assert set(keys)=={(v,n,m) for v in [.96,1,1.04] for n,m,_ in settings}
newseeds={20261201+mi*1000000+bi*100000+start for mi in range(3) for bi,(n,m,reps) in enumerate(settings) for start in range(0,reps,250 if n<=60 else 100)}
old14={20261130+mi*1000000+bi*100000+start for mi in range(3) for bi,(n,m,reps) in enumerate(settings) for start in range(0,reps,250 if n<=60 else 100)}
old13={20261129+si*100000+start for si in range(5) for start in range(0,20000,250)}
assert len(newseeds)==840 and not (newseeds & (old14|old13))
for r in rows:
 v=float(r['multiplier']);n,m=int(r['N']),int(r['M']);ch=a.copy();ch[1]=(1-v)/4+v*a[1];gap=np.ptp(channel_eig(ch))
 assert int(r['budget'])==2*n*10*(m+1)
 assert int(r['reps'])==next(reps for nn,mm,reps in settings if nn==n and mm==m)
 for e in [0.,.01,.05,.2]:np.testing.assert_allclose((float(r['rate_rule'])-float(r[f'rate_fixed_{e}']))*gap,float(r[f'gain_vs_{e}']),atol=1e-14)
checks=[]
for s in summary:
 e=float(s['comparator_eps']);G=np.mean([float(r[f'gain_vs_{e}']) for r in rows]);S=np.sqrt(sum(float(r[f'se_vs_{e}'])**2 for r in rows))/9
 expected=[G,S,G/S,norm.sf(G/S),G-2.4977054744*S,G+2.4977054744*S]
 np.testing.assert_allclose(expected,[float(s[k]) for k in ['mean_gain','se','one_sided_z','one_sided_p','bonf95_lo','bonf95_hi']],rtol=1e-9,atol=1e-12)
 checks.append({'comparator':e,'z':G/S,'one_sided_p':float(norm.sf(G/S))})
verdict='CONFIRMED' if all(r['z']>1.645 for r in checks) else 'NOT CONFIRMED'
assert all(r['verdict']==verdict for r in summary)
out={'plan_commit':manifest['plan_commit'],'one_run_manifest':'completed','frozen_input_and_script_hashes':'match','sampling_kernel_matches_frozen_code':True,'seed_blocks':840,'seed_overlap_with_exp13_14':0,'cells':9,'total_replicates':sum(int(r['reps']) for r in rows),'N2':10,'equal_likelihood_budgets':[7200,28800,115200],'weights':'1/9 per cell','primary_threshold':'all z > 1.645','verdict':verdict,'joint_one_sided_p':max(r['one_sided_p'] for r in checks),'arithmetic_and_gain_identities':'verified','component_tests':checks,'simulation_rerun_performed':False}
(ROOT/'results/15_verification.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
