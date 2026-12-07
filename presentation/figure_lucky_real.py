"""Slide 5 figure from simulation: 8 equally good experiments (Exp 20 class), how often each has the top estimated score.
Run: python presentation/figure_lucky_real.py   (needs numpy, scipy, matplotlib). Writes presentation/figures/f_lucky.png.
Seed 20261206, N = 240, 20,000 runs. All eight true scores are set equal, so a fair share is 12.5% each."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
sys.path.insert(0,os.path.join(ROOT,'experiments'))
import local_class_18 as L
RED='#CC0033';GREY='#5F6A72';LG='#C8CDD1'
def run(N=240,reps=20000,seed=20261206,chunk=2000,keep=False):
    rng=np.random.default_rng(seed);K=L.K;wins=np.zeros(K);est=[]
    for _ in range(reps//chunk):
        mu=np.full((chunk,K),L.MU0);a=L.chan(L.P,L.v_of_mu(mu))
        th=rng.integers(L.T,size=(chunk,K,N));rows=np.take_along_axis(a,th[...,None],axis=2)
        cnt=rng.multinomial(L.N2,rows/rows.sum(-1,keepdims=True))
        lr=np.log(a/a.mean(2,keepdims=True));lrr=np.take_along_axis(lr,th[...,None],axis=2)
        s=((cnt*lrr).sum(-1)/L.N2).mean(-1)
        np.add.at(wins,s.argmax(1),1);est.append(s)
    return (wins/reps,np.concatenate(est)) if keep else wins/reps
def make(out):
    plt.rcParams.update({'font.size':15,'font.family':'DejaVu Sans'})
    w=run();o=np.argsort(L.SIG,kind='stable');pct=100*w[o]
    from matplotlib.colors import LinearSegmentedColormap
    cm=LinearSegmentedColormap.from_list('gr',['#8C969E',RED]);cols=[cm(i/7) for i in range(8)]
    f,a=plt.subplots(figsize=(5.8,4.0));b=a.bar(range(8),pct,color=cols,width=.8,zorder=2)
    a.axhline(12.5,color='k',ls=':',lw=1.5,zorder=0);a.text(-.45,13.3,'fair share: 12.5%',ha='left',fontsize=13)
    for r,v in zip(b,pct):a.text(r.get_x()+r.get_width()/2,v-.6,f'{v:.0f}',ha='center',va='top',fontsize=13,color='white',fontweight='bold',zorder=3)
    a.set_ylabel('% of runs it is picked',fontsize=14);a.set_ylim(0,24.5);a.set_yticks([0,5,10,15,20])
    a.set_xticks([0,7]);a.set_xticklabels(['steady score\n(splits the states\nin half)','noisy score\n(singles out\none state)'],fontsize=12);a.tick_params(axis='x',length=0)
    a.annotate('',xy=(5.7,-.07),xytext=(1.3,-.07),xycoords=('data','axes fraction'),arrowprops=dict(arrowstyle='->',color=GREY,lw=1.5))
    a.set_title('Prior $p$: $\\theta\\sim$ Uniform$\\{1,\\ldots,8\\}$. 8 experiments, all truly equal.\nWhich one has the top score (estimated EIG)?',fontsize=12.5)
    [a.spines[s].set_visible(False) for s in ('top','right')]
    f.savefig(os.path.join(out,'f_lucky.png'),dpi=400,bbox_inches='tight');plt.close();print('lucky winners %:',pct.round(1))
def make_hist(out):
    """Real spread of the estimated score for the steadiest and the noisiest experiment (same runs as make)."""
    plt.rcParams.update({'font.size':14,'font.family':'DejaVu Sans'})
    _,e=run(keep=True);k0=int(np.argmin(L.SIG));k1=int(np.argmax(L.SIG))
    f,a=plt.subplots(figsize=(5.8,3.6));bins=np.linspace(.06,.18,61)
    a.hist(e[:,k0],bins=bins,color='#8C969E',alpha=.75,label='steady:\n"1-4 or 5-8?"')
    a.hist(e[:,k1],bins=bins,color=RED,alpha=.55,label='noisy:\n"is it 1?"');a.set_ylim(0,a.get_ylim()[1]*1.12)
    a.axvline(L.MU0,color='k',ls=':',lw=1.5);a.text(L.MU0+.003,a.get_ylim()[1]*.97,'true EIG\n(same for both)',fontsize=11.5,va='top',ha='left')
    a.set_xlabel('estimated EIG in one run (nats)');a.set_yticks([]);a.legend(frameon=False,fontsize=11.5,loc='upper left',bbox_to_anchor=(-.03,1.02))
    a.set_title('Simulated: 20,000 runs, N = 240',fontsize=12,color=GREY)
    [a.spines[k].set_visible(False) for k in ('top','right','left')]
    f.savefig(os.path.join(out,'f_lucky_spread.png'),dpi=400,bbox_inches='tight');plt.close()
    print('sd steady %.4f noisy %.4f; share above 0.14: steady %.3f noisy %.3f'%(e[:,k0].std(),e[:,k1].std(),(e[:,k0]>.14).mean(),(e[:,k1]>.14).mean()))
if __name__=='__main__':
    out=os.path.join(HERE,'figures');os.makedirs(out,exist_ok=True);make(out);make_hist(out)
