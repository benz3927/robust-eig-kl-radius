"""Regenerate presentation-sized scientific figures from saved project CSVs."""
from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'presentation/.build/assets';OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.size':18,'axes.spines.top':False,'axes.spines.right':False,'legend.fontsize':14})
a=np.genfromtxt(ROOT/'results/00_baseline.csv',delimiter=',',names=True,deletechars='')
fig,ax=plt.subplots(figsize=(9.5,4.7));ax.plot(a['x'],a['eig_exact'],'k-',lw=2.5,label='exact nominal EIG')
ax.plot(a['x'],a['reig_sampled_eps_0.0'],'o',label='NMC estimate, ε = 0');ax.set(xlabel='design x',ylabel='information (nats)');ax.legend();fig.tight_layout();fig.savefig(OUT/'baseline.png',dpi=150);plt.close(fig)
a=np.genfromtxt(ROOT/'results/05_competing_designs.csv',delimiter=',',names=True,deletechars='')
fig,ax=plt.subplots(figsize=(9.5,4.7))
for name,c in [('sharp','#b43c3c'),('broad','#2474a4')]:ax.plot(a['eps'],a[f'{name}_reig'],'o-',color=c,lw=2.5,label=f'REIG: {name}')
ax.axvspan(.15,.2,alpha=.12,color='gray');ax.set(xlabel='KL radius ε',ylabel='REIG (nats)');ax.legend();fig.tight_layout();fig.savefig(OUT/'sensor_switch.png',dpi=150);plt.close(fig)
a=np.genfromtxt(ROOT/'results/03_two_tests.csv',delimiter=',',names=True,deletechars='')
fig,ax=plt.subplots(figsize=(9.5,4.7));ax.plot(a['eps'],a['reig_B'],lw=2.5,label='REIG, test B');ax.plot(a['eps'],a['true_worst_B'],'--',lw=2.5,label='true worst case, test B');ax.set(xlabel='KL radius ε',ylabel='information (nats)');ax.legend();fig.tight_layout();fig.savefig(OUT/'tangent_gap.png',dpi=150);plt.close(fig)
rows=list(csv.DictReader(open(ROOT/'results/12_equal_work_summary.csv')))
fig,ax=plt.subplots(figsize=(9.5,4.7))
for name in ['zero','capped discrepancy','fixed .05','fixed .2']:
 s=[r for r in rows if r['method']==name and float(r['multiplier'])==1.]
 ax.plot([float(r['likelihood_budget']) for r in s],[float(r['mean_nominal_regret']) for r in s],'o-',lw=2,label=name)
ax.set(xscale='log',xlabel='likelihood evaluations',ylabel='mean nominal regret (nats)');ax.legend();fig.tight_layout();fig.savefig(OUT/'equal_work.png',dpi=150);plt.close(fig)
rows=list(csv.DictReader(open(ROOT/'results/11_finite_sample_prior.csv')))
fig,ax=plt.subplots(figsize=(9.5,4.7))
for name in ['asymptotic','rank']:
 s=[r for r in rows if r['method']==name]
 ax.plot([int(r['n']) for r in s],[float(r['coverage']) for r in s],'o-',lw=2.5,label=name)
ax.axhline(.95,color='black',ls=':',label='95% target');ax.set(xscale='log',xlabel='real Gaussian prior observations n',ylabel='KL containment frequency',ylim=(.4,1.));ax.legend();fig.tight_layout();fig.savefig(OUT/'gaussian_coverage.png',dpi=150);plt.close(fig)
print('Generated five presentation figures from recorded CSVs.')
