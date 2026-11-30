"""Independent arithmetic/provenance checks and figures for Exp 21--23; no sampling."""
from pathlib import Path
import hashlib,json,math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
folders=['21_transfer_stress','22_pharmacokinetic_transfer','23_pk_discrepancy'];checks=[]
for folder in folders:
 out=ROOT/'results'/folder;m=json.loads((out/'manifest.json').read_text());assert m['status']=='completed'
 for p,d in m.get('source_sha256',m.get('input_sha256',{})).items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==d,p
 for p,d in m['output_sha256'].items():assert hashlib.sha256((out/p).read_bytes()).hexdigest()==d,p
 checks.append(dict(experiment=folder,source_hashes='match',output_hashes='match'))
r21=json.loads((ROOT/'results/21_transfer_stress/summary.json').read_text())
for c in r21['cells']:
 full=json.loads((ROOT/'results/21_transfer_stress'/f'{c["family"]}_{c["N"]}.json').read_text())
 assert len(full['per_model'])==24
 for name,v in c['summary'].items():
  g=np.array([m['metrics'][name]['gain_vs_zero'] for m in full['per_model']]);assert np.isclose(g.mean(),v['gain_vs_zero'],rtol=1e-12,atol=1e-15)
  assert np.isclose(g.std(ddof=1)/np.sqrt(24),v['cluster_se'],rtol=1e-12,atol=1e-15)
for folder in folders[1:]:
 out=ROOT/'results'/folder;r=json.loads((out/'summary.json').read_text());truth=np.array(r['reference13'])
 for bi,c in enumerate(r['results']):
  blocks=[json.loads((out/f'block_{bi}_{i}.json').read_text()) for i in range(30)]
  assert sum(b['likelihood_evaluations'] for b in blocks)==300*c['likelihood_evaluations_per_replicate']
  picks={k:np.concatenate([b['picks'][k] for b in blocks]) for k in blocks[0]['picks']}
  for key,v in c['summary'].items():
   d=truth[picks[key]]-truth[picks['zero']]
   assert len(d)==300 and np.isclose(d.mean(),v['gain_vs_zero'],rtol=1e-12,atol=1e-15)
   assert np.isclose(d.std(ddof=1)/np.sqrt(300),v['se'],rtol=1e-12,atol=1e-15)
  if 'discrepancy_minus' in c:
   for key,v in c['discrepancy_minus'].items():
    d=truth[picks['discrepancy']]-truth[picks[key]]
    assert np.isclose(d.mean(),v['gain'],rtol=1e-12,atol=1e-15)
    assert np.isclose(d.std(ddof=1)/np.sqrt(300),v['se'],rtol=1e-12,atol=1e-15)
m23=json.loads((ROOT/'results/23_pk_discrepancy/manifest.json').read_text())
assert hashlib.sha256((ROOT/'results/22_pharmacokinetic_transfer/summary.json').read_bytes()).hexdigest()==m23['assessment_reference_sha256']
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(9,4.8),layout='constrained');y=np.arange(6)
values=[c['summary']['plugin']['gain_vs_zero']*1000 for c in r21['cells']];errors=[1.96*c['summary']['plugin']['cluster_se']*1000 for c in r21['cells']]
ax.errorbar(values,y,xerr=errors,fmt='o',capsize=3,color='#236078');ax.axvline(0,color='0.5',lw=1)
ax.set_yticks(y,[f'{c["family"].replace("_"," ")} / N={c["N"]}' for c in r21['cells']]);ax.invert_yaxis();ax.set_xlabel('Plug-in gain over zero radius (millinats)')
ax.set_title('Exploratory transfer: the current rule does not reliably generalize\nMarginal normal 95% intervals over 24 independent model clusters')
fig.savefig(ROOT/'docs/figures/21_transfer_stress.png',dpi=180)
r23=json.loads((ROOT/'results/23_pk_discrepancy/summary.json').read_text())
fig,axs=plt.subplots(1,2,figsize=(10,4.6),layout='constrained',sharex=True)
keys=['schedule','plugin','discrepancy','fixed 0.01','fixed 0.05','fixed 0.2']
for ax,c in zip(axs,r23['results']):
 ax.errorbar([c['summary'][k]['gain_vs_zero'] for k in keys],range(len(keys)),xerr=[1.96*c['summary'][k]['se'] for k in keys],fmt='o',capsize=3,color='#236078');ax.axvline(0,color='0.5',lw=1)
 ax.set_yticks(range(len(keys)),keys);ax.invert_yaxis();ax.set_xlabel('Selected EIG gain over zero (nats)');ax.set_title(f'N={c["N"]}, M={c["M"]}')
fig.suptitle('Pharmacokinetic application: positive radii help, calibration is still weak\nExp 23, 300 paired replicates; marginal normal 95% intervals',fontsize=12)
fig.savefig(ROOT/'docs/figures/23_pk_transfer.png',dpi=180)
result=dict(experiments=checks,arithmetic='reconstructed from per-model summaries and raw per-replicate choices',simulation_rerun=False,uncertainty='Exploratory marginal intervals; not simultaneous or a confirmation test',reference='9 vs 13 node quadrature checked, not a rigorous reference-error bound')
(ROOT/'results/transfer_independent_review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
