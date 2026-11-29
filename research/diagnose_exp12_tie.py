"""Reproduce the Exp 12 base-model tie diagnostics, without tuning any selector."""
import csv,json,sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.q01_selection import channel_traces,channel_eig,capped_discrepancy_radius
plan=json.loads((ROOT/'research/q01_confirmation_plan.json').read_text())
a=np.array(plan['channels']);n,m,n2=plan['N'],plan['M'],plan['N2'];reps=plan['repetitions']
means=[];radii=[]
for start in range(0,reps,250):
    u,l,_=channel_traces(a,n,m,n2=n2,reps=min(250,reps-start),rng=plan['confirmation_seed']+100000+start)
    means.append(u.mean(axis=-1));radii.extend(capped_discrepancy_radius(u,l))
means=np.concatenate(means);truth=channel_eig(a)
choices=[r for r in csv.DictReader(open(ROOT/'results/12_equal_work_choices.csv')) if float(r['multiplier'])==1 and int(r['N'])==n and int(r['M'])==m]
z=np.array([int(r['pick_zero']) for r in choices]);rule=np.array([int(r['pick_capped_discrepancy']) for r in choices])
np.testing.assert_array_equal(means.argmax(axis=-1),z)
flip=z!=rule;correct=rule==truth.argmax()
small,big=a.min(),a.max();c=np.log(big/small);delta=.05;k,y=a.shape[0],a.shape[-1]
terms=[c*np.sqrt(2*np.log(4*k/delta)/n),(big-small)/small*np.sqrt(np.log(4*k*y/delta)/(2*m)),c*np.sqrt(2*n**(-.5))]
result={'source':'Exp 12 base case; same original simulation seeds, 20,000 replicates','nominal_eig':truth.tolist(),'nominal_gap':float(np.ptp(truth)),'nm_estimator_mean':means.mean(axis=0).tolist(),'nm_estimator_sd_across_replicates':means.std(axis=0,ddof=1).tolist(),'nm_estimator_bias':(means.mean(axis=0)-truth).tolist(),'fraction_choice_changed':float(flip.mean()),'rule_correct_given_change':float(correct[flip].mean()),'net_pick_rate_gain':float(correct.mean()-np.mean(z==truth.argmax())),'median_radius':float(np.median(radii)),'cap_fraction_reached':float(np.mean(np.array(radii)>=n**(-.5))),'proof_parameters':{'a':float(small),'b':float(big),'C':float(c),'delta':delta,'N':n,'M':m},'proof_regret_bound_tau0':float(2*sum(terms)),'trivial_regret_bound_log_J':float(np.log(y)),'interpretation':'Large proof bound is vacuous at this budget. Bias favors the better design, but this observation does not by itself isolate a causal explanation for the average estimator losing.'}
(ROOT/'results/13_tie_diagnostics.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
