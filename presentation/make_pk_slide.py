"""Slide-sized Exp 23 figure; all numbers and percentages use the same run."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
r=json.loads((ROOT/'results/23_pk_discrepancy/summary.json').read_text())
bg='#0f1218';fg='#e6e8ee';muted='#b3bfd0';blue='#7cc4e8'
plt.rcParams.update({'font.family':'Arial','font.size':15,'figure.facecolor':bg,'axes.facecolor':bg,'text.color':fg,'axes.labelcolor':fg,'xtick.color':muted,'ytick.color':fg,'axes.edgecolor':muted,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(1,2,figsize=(11.2,3.6),layout='constrained',sharex=True)
keys=['schedule','plugin','discrepancy','fixed 0.01','fixed 0.05','fixed 0.2'];labels=['Schedule','Plug-in','Discrepancy','Fixed .01','Fixed .05','Fixed .2']
for ax,c in zip(axs,r['results']):
 ax.errorbar([c['summary'][k]['gain_vs_zero'] for k in keys],range(6),xerr=[1.96*c['summary'][k]['se'] for k in keys],fmt='o',capsize=3,color=blue,markersize=5)
 ax.axvline(0,color=muted,lw=1);ax.set_yticks(range(6),labels);ax.invert_yaxis();ax.set_title(f'N={c["N"]}, M={c["M"]}',fontsize=18);ax.set_xlabel('EIG gain over zero (nats)',fontsize=14);ax.tick_params(axis='x',labelsize=13)
 ax.set_xlim(-.004,.06)
p=ROOT/'presentation/.build/assets/pk_exp23.png';p.parent.mkdir(parents=True,exist_ok=True);fig.savefig(p,dpi=180)
print('Exp23 plug-in regret reductions:',[100*c['summary']['plugin']['gain_vs_zero']/c['summary']['zero']['regret'] for c in r['results']])
