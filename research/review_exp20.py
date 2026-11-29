"""Audit saved Exp 20 arithmetic/provenance and make a figure; no simulations."""
from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy.stats import norm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/20_fixed_class'
m=json.loads((OUT/'manifest.json').read_text());r=json.loads((OUT/'confirmation.json').read_text())
assert m['status']=='completed'
for name,digest in m['input_sha256'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
for name,digest in m['output_sha256'].items():assert hashlib.sha256((OUT/name).read_bytes()).hexdigest()==digest,name
cells=r['cells'];assert len(cells)==8
assert {(c['N'],c['tau']) for c in cells}=={(n,t) for n in [240,480] for t in [.0086,.0121,.0172,.0243]}
for c in cells:
 assert c['inst']==(10000 if c['N']==240 else 8000)
 assert c['reference_protocol_evaluations']==8*c['N']*10*9
 assert c['additional_calibration_evaluations']==0
 assert 0<=c['lam_hat_mean']<=1
for key,v in r['primary'].items():
 gain=sum(c['rule_minus'][key]['gain'] for c in cells)/8
 se=math.sqrt(sum(c['rule_minus'][key]['se']**2 for c in cells))/8
 assert math.isclose(gain,v['gain'],rel_tol=1e-13)
 assert math.isclose(se,v['se'],rel_tol=1e-13)
 assert math.isclose(gain/se,v['z'],rel_tol=1e-13)
 assert math.isclose(norm.sf(gain/se),v['one_sided_p'],rel_tol=1e-12,abs_tol=1e-300)
verdict='CONFIRMED' if all(v['z']>1.645 for v in r['primary'].values()) else 'NOT CONFIRMED'
assert verdict==r['verdict']==m['verdict']
summary={'verdict':verdict,'frozen_hashes':'match','output_hashes':'match','unique_cells':8,'instances':sum(c['inst'] for c in cells),'same_tau_mixture_at_both_budgets':True,'normal_IUT_p':max(v['one_sided_p'] for v in r['primary'].values()),'clipped_designs':sum(c['clipped_designs'] for c in cells),'max_target_vs_realized_error':max(c['max_truth_error'] for c in cells),'simulation_rerun':False}
(OUT/'independent_review.json').write_text(json.dumps(summary,indent=2)+'\n')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(1,2,figsize=(10,4),layout='constrained',sharex=True)
for ax,n in zip(axs,[240,480]):
 cs=[c for c in cells if c['N']==n];y=np.arange(4)
 gains=[c['rule_minus']['zero']['gain'] for c in cs];err=[1.96*c['rule_minus']['zero']['se'] for c in cs]
 ax.errorbar(np.array(gains)*1000,y,xerr=np.array(err)*1000,fmt='o',color='#236078',capsize=3)
 v=r['per_budget'][str(n)]['zero'];ax.errorbar(v['gain']*1000,4,xerr=1.96*v['se']*1000,fmt='D',color='#b65c36',capsize=4)
 ax.axvline(0,color='0.5',lw=1);ax.set_yticks(range(5),[f'tau={c["tau"]}' for c in cs]+['Fixed-mixture mean']);ax.invert_yaxis();ax.set_title(f'N = {n:,}');ax.set_xlabel('Selected EIG gain over zero radius (millinats)')
fig.suptitle('Exp 20: one fixed mixture at both budgets\nPoints and marginal normal 95% intervals; aggregate joint test reported separately',fontsize=12)
fig.savefig(OUT/'benefit_over_zero.png',dpi=180);(ROOT/'docs/figures').mkdir(exist_ok=True)
fig.savefig(ROOT/'docs/figures/20_fixed_class.png',dpi=180)
print(json.dumps(summary,indent=2))
