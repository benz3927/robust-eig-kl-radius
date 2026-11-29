"""Audit saved Exp 14 summaries; no model simulations or primary-criterion changes."""
import csv,json,hashlib,sys
from pathlib import Path
import numpy as np
from scipy.stats import norm
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.q01_selection import channel_eig
cfg=json.loads((ROOT/'research/q01_confirmation_plan.json').read_text());a=np.array(cfg['channels']);n2=cfg['N2']
rows=list(csv.DictReader(open(ROOT/'results/14_prospective_cells.csv')))
keys=[(float(r['multiplier']),int(r['N']),int(r['M'])) for r in rows]
assert len(keys)==len(set(keys))==9
assert set(keys)=={(v,n,m) for v in [.96,1,1.04] for n,m in [(60,5),(120,11),(240,23)]}
for r in rows:
 ch=a.copy();v=float(r['multiplier']);ch[1]=(1-v)/4+v*a[1];gap=abs(np.diff(channel_eig(ch))[0]);n,m=int(r['N']),int(r['M'])
 assert int(r['budget'])==2*n*n2*(m+1)
 for e in [0.,.01,.05,.2]:
  np.testing.assert_allclose((float(r['rate_rule'])-float(r[f'rate_fixed_{e}']))*gap,float(r[f'gain_vs_{e}']),atol=1e-14)
summary=list(csv.DictReader(open(ROOT/'results/14_prospective_summary.csv')));crit=norm.ppf(1-.05/8);secondary=[]
for s in summary:
 e=float(s['comparator_eps']);g=np.array([float(r[f'gain_vs_{e}']) for r in rows]);se=np.array([float(r[f'se_vs_{e}']) for r in rows]);G=g.mean();S=np.sqrt(np.sum(se**2))/9
 np.testing.assert_allclose([G,S,G-crit*S,G+crit*S],[float(s[x]) for x in ['mean_gain','se','adj95_lo','adj95_hi']],atol=1e-14)
 secondary.append({'comparator_eps':e,'mean_gain':G,'se':S,'normal_one_sided_p':float(norm.sf(G/S))})
assert all(r['verdict']=='PARTIAL' for r in summary)
record={'scope':'Recalculation from saved cell summaries and code inspection; the nine simulation cells were not rerun for this audit.','primary_verdict':'PARTIAL','saved_summary_arithmetic':'matches','unique_cells':9,'equal_cell_weights':1/9,'actual_N2':n2,'plan_discrepancy':'Original plan says N2=5, but its listed budgets and implementation use N2=10. Documented after results; not silently rewritten.','secondary_analysis':{'status':'post-hoc; not the prospective decision rule','hypothesis':'all four equal-weight mean gains positive','normal_IUT_p_max':max(r['normal_one_sided_p'] for r in secondary),'components':secondary,'limits':'Normal approximation, fixed comparator/weight assumptions, inherited pilot selection and plan inconsistency; does not establish a general Q01 solution or replace the original PARTIAL verdict.'},'source_hashes':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in ['results/14_prospective_cells.csv','results/14_prospective_summary.csv','experiments/14_prospective_budget_range.py']}}
(ROOT/'results/14_verification.json').write_text(json.dumps(record,indent=2));print(json.dumps(record,indent=2))
