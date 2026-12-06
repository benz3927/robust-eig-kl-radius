"""Slide 5 figure from simulation: 8 equally good experiments (Exp 20 class), how often each has the top estimated score.
Run: python presentation/figure_lucky_real.py   (needs numpy, scipy, matplotlib). Writes presentation/figures/f_lucky.png.
Seed 20261206, N = 240, 20,000 runs. All eight true scores are set equal, so a fair share is 12.5% each."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
sys.path.insert(0,os.path.join(ROOT,'experiments'))
import local_class_18 as L
RED='#CC0033';GREY='#5F6A72';LG='#C8CDD1'
def run(N=240,reps=20000,seed=20261206,chunk=2000):
    rng=np.random.default_rng(seed);K=L.K;wins=np.zeros(K)
    for _ in range(reps//chunk):
        mu=np.full((chunk,K),L.MU0);a=L.chan(L.P,L.v_of_mu(mu))
        th=rng.integers(L.T,size=(chunk,K,N));rows=np.take_along_axis(a,th[...,None],axis=2)
        cnt=rng.multinomial(L.N2,rows/rows.sum(-1,keepdims=True))
        lr=np.log(a/a.mean(2,keepdims=True));lrr=np.take_along_axis(lr,th[...,None],axis=2)
        s=((cnt*lrr).sum(-1)/L.N2).mean(-1)
        np.add.at(wins,s.argmax(1),1)
    return wins/reps
def make(out):
    plt.rcParams.update({'font.size':15,'font.family':'DejaVu Sans'})
    w=run();o=np.argsort(L.SIG,kind='stable');pct=100*w[o]
    from matplotlib.colors import LinearSegmentedColormap
    cm=LinearSegmentedColormap.from_list('gr',['#8C969E',RED]);cols=[cm(i/7) for i in range(8)]
    f,a=plt.subplots(figsize=(5.2,3.9));b=a.bar(range(8),pct,color=cols,width=.8)
    a.axhline(12.5,color='k',ls=':',lw=1.5);a.text(-.45,13.4,'if picks were fair: 12.5%',ha='left',fontsize=13)
    for r,v in zip(b,pct):a.text(r.get_x()+r.get_width()/2,v+.5,f'{v:.0f}%',ha='center',fontsize=12.5)
    a.set_ylabel('% of runs it is picked',fontsize=14);a.set_ylim(0,24.5);a.set_yticks([0,5,10,15,20])
    a.set_xticks([0,7]);a.set_xticklabels(['steady\n"1-4 or 5-8?"','noisy\n"is it 1?"'],fontsize=13);a.tick_params(axis='x',length=0)
    a.annotate('',xy=(5.6,-.075),xytext=(1.4,-.075),xycoords=('data','axes fraction'),arrowprops=dict(arrowstyle='->',color=GREY,lw=1.5))
    a.set_title('8 experiments, all truly equal.\nWhich one has the top estimated score?',fontsize=13.5)
    [a.spines[s].set_visible(False) for s in ('top','right')]
    f.savefig(os.path.join(out,'f_lucky.png'),dpi=200,bbox_inches='tight');plt.close();print('lucky winners %:',pct.round(1))
if __name__=='__main__':
    out=os.path.join(HERE,'figures');os.makedirs(out,exist_ok=True);make(out)
