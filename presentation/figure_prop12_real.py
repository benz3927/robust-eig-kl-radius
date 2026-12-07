"""Slide 8 figure from simulation: the exact Proposition 12 example
(research/q01_prop12_realizable_example.md). Uniform prior on 8 states.
Experiment A: 5/1/1/1 outcome partition, EIG 1.074 nats, sampled values log(8/5) or log(8).
Experiment B: 4/4 partition, EIG log(2) = 0.693, every sampled value equal to log(2).
For each radius we count how often the robust estimate picks the truly better A (ties go to A).
Run: python presentation/figure_prop12_real.py   Seed 20261206, N = 10, 20,000 runs. Exploratory, made for the talk."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT)
from src.q01_selection import robust_mean_batch
RED='#CC0033';GREY='#5F6A72';LG='#C8CDD1'
def run(N=10,reps=20000,seed=20261206,radii=(0.,.01,.05,.2)):
    rng=np.random.default_rng(seed)
    dA=np.where(rng.random((reps,N))<5/8,np.log(8/5),np.log(8.));b=np.log(2.)
    return {e:float(np.mean(robust_mean_batch(dA,e)>=b)) for e in radii}
def make(out,N=10):
    plt.rcParams.update({'font.size':14,'font.family':'DejaVu Sans'})
    r=run(N);labs=['0\n(plain EIG)','0.01','0.05','0.2'];v=[100*x for x in r.values()]
    f,a=plt.subplots(figsize=(5.6,4.2));b=a.bar(range(4),v,color=[GREY,RED,RED,RED],width=.7)
    for q,x in zip(b,v):a.text(q.get_x()+q.get_width()/2,x-4,f'{x:.0f}%',ha='center',va='top',color='white',fontweight='bold',fontsize=14)
    a.set_xticks(range(4));a.set_xticklabels(labs);a.set_xlabel(r'radius $\varepsilon$');a.set_ylabel('% of runs that pick A');a.set_ylim(0,100)
    a.set_title('Prior $p$: $\\theta\\sim$ Uniform$\\{1,\\ldots,8\\}$. Two experiments, exact outcome probabilities.\nA is truly better (EIG 1.07 vs 0.69). How often do we pick A?\nSimulated: N = %d samples, 20,000 runs'%N,fontsize=11.5)
    [a.spines[k].set_visible(False) for k in ('top','right')]
    f.savefig(os.path.join(out,'f_ab_real.png'),dpi=400,bbox_inches='tight');plt.close();print({k:round(100*x,1) for k,x in r.items()})
if __name__=='__main__':
    out=os.path.join(HERE,'figures');os.makedirs(out,exist_ok=True);make(out)
