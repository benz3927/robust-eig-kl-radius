"""Q01 confirmation: nominal regret at exactly equal likelihood-evaluation cost.

Model selected in exploratory pilots; all 36 pilots are retained. This experiment
uses fresh seeds. Selector sees only U/L simulation traces. Exact EIG is evaluated
AFTER selection and is never a tuning input. All disclosed neighbors and baselines
are reported, including failures. Statistical evidence, not a universal theorem.
"""
import csv,json,time
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from _common import RESULTS,ROOT
from src.q01_selection import (channel_traces,channel_eig,robust_mean_batch,
                               capped_discrepancy_radius)

plan=json.loads((Path(ROOT)/'research/q01_confirmation_plan.json').read_text())
base=np.asarray(plan['channels']);methods=plan['methods'];out=[];summary=[];differences=[];timing={}
# Bonferroni family: 3 neighboring models x 6 rule-baseline comparisons at the main budget.
z=norm.ppf(1-.05/(2*3*6))
settings=[(r,60,5,plan['repetitions']) for r in plan['reliability_multipliers']]
settings += [(1.,n,m,plan['schedule_repetitions']) for n,m in plan['budget_schedule'][1:]]
for setting,(mult,n,m,reps) in enumerate(settings):
    channels=base.copy();channels[1]=(1-mult)/4+mult*base[1]
    assert np.all(channels>0) and np.allclose(channels.sum(axis=-1),1)
    collected=[];radii=[];costs=[];t0=time.perf_counter()
    for start in range(0,reps,250):
        count=min(250,reps-start);seed=plan['confirmation_seed']+setting*100000+start
        u,l,cost=channel_traces(channels,n,m,n2=plan['N2'],reps=count,rng=seed)
        e=capped_discrepancy_radius(u,l);radii.extend(e)
        scores=[u.mean(axis=-1),robust_mean_batch(u,e[:,None])]
        scores.extend(robust_mean_batch(u,x) for x in plan['fixed_radii'])
        scores.append((u.mean(axis=-1)+l.mean(axis=-1))/2)
        more,_,cost_more=channel_traces(channels,n//2,2*m+1,n2=plan['N2'],reps=count,rng=seed+50000000)
        assert cost==cost_more==2*n*plan['N2']*(m+1)
        scores.append(more.mean(axis=-1))
        collected.append(np.stack([s.argmax(axis=-1) for s in scores],axis=-1));costs.append(cost)
    picks=np.concatenate(collected)
    # External reference: executed after the selector returned all its choices.
    truth=channel_eig(channels);quality=truth[picks];regret=truth.max()-quality
    for i,name in enumerate(methods):
        values=regret[:,i];se=values.std(ddof=1)/np.sqrt(reps)
        summary.append([mult,n,m,reps,name,costs[0],float(values.mean()),float(se),float(np.mean(picks[:,i]==truth.argmax())),float(np.median(radii))])
    for i,name in enumerate(methods):
        if i==1:continue
        gain=quality[:,1]-quality[:,i];se=gain.std(ddof=1)/np.sqrt(reps)
        differences.append([mult,n,m,name,reps,float(gain.mean()),float(gain.mean()-z*se),float(gain.mean()+z*se),z])
    for r in range(reps):
        out.append([mult,n,m,r,float(radii[r]),costs[0],*picks[r].tolist()])
    timing[str((mult,n,m))]=time.perf_counter()-t0
    print(f'mult={mult} N={n} M={m} B={costs[0]} truth={truth} reps={reps} elapsed={timing[str((mult,n,m))]:.1f}s',flush=True)
    for row in summary[-len(methods):]: print(f'  {row[4]:19} pick-rate={row[8]:.4f} regret={row[6]:.6f}',flush=True)
    for row in differences[-6:]: print(f'  rule minus {row[3]:17} gain={row[5]:+.6f} simultaneous95%=[{row[6]:+.6f},{row[7]:+.6f}]',flush=True)

for name,header,rows in [
 ('12_equal_work_summary.csv',['multiplier','N','M','reps','method','likelihood_budget','mean_nominal_regret','regret_se','optimal_pick_rate','median_selected_eps'],summary),
 ('12_equal_work_gains.csv',['multiplier','N','M','comparator','reps','rule_mean_eig_gain','simultaneous95_lo','simultaneous95_hi','normal_critical_value'],differences),
 ('12_equal_work_choices.csv',['multiplier','N','M','rep','eps','likelihood_budget',*['pick_'+x.replace(' ','_') for x in methods]],out)]:
    with open(Path(RESULTS)/name,'w',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
(Path(RESULTS)/'12_equal_work_metadata.json').write_text(json.dumps({'plan':plan,'total_seconds_by_setting':timing,'cost_accounting':'K*N*N2*(M+1) conditional-likelihood evaluations per procedure per replicate. U and L share own/inner evaluations. Radius uses only traces. No validation calls. Exact references are external assessment only. More-inner comparator halves N and uses 2M+1.','intervals':'Normal paired-gain intervals with Bonferroni correction across the 18 main-budget comparisons. Evidence only, not exact finite-sample intervals. Schedule comparisons are exploratory.','limitations':'Pilot-selected tractable finite-channel family. Exact enumeration could solve these tiny models cheaply. Conclusions compare the declared simulation estimators, not all possible algorithms.','optional_draw_accounting_main':{'standard_per_replicate':{'prior_parameter_draws':2*(plan['N']+plan['M']),'outcome_draws':2*plan['N']*plan['N2']},'more_inner_per_replicate':{'prior_parameter_draws':2*(plan['N']//2+2*plan['M']+1),'outcome_draws':plan['N']*plan['N2']},'external_reference':'48 conditional probabilities in each two-design/six-state/four-outcome reference table; excluded from the selector and training budget. Exact summation only assesses the selected designs.'}},indent=2))
fig,axes=plt.subplots(1,2,figsize=(12,4.4))
for name in methods:
    vals=[r for r in summary if r[4]==name and r[1]==60]
    axes[0].errorbar([r[0] for r in vals],[r[6] for r in vals],yerr=[1.96*r[7] for r in vals],fmt='o-',label=name,capsize=2)
    vals=[r for r in summary if r[4]==name and r[0]==1.]
    axes[1].plot([r[5] for r in vals],[r[6] for r in vals],'o-',label=name)
axes[0].set_xlabel('multiplier of second channel signal');axes[1].set_xlabel('likelihood evaluations per procedure (log scale)');axes[1].set_xscale('log')
for ax in axes:ax.set_ylabel('mean nominal EIG regret (nats)');ax.legend(fontsize=7)
axes[0].set_title('Fresh-seed equal-work comparison');axes[1].set_title('Increasing N and M, base channel')
fig.tight_layout();fig.savefig(Path(RESULTS)/'12_equal_work_selection.png',dpi=160);plt.close(fig)
print('Saved all methods, costs, paired gains, choices, metadata and figure.',flush=True)
