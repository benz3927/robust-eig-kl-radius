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
    from matplotlib.patches import Rectangle
    plt.rcParams.update({'font.size':15,'font.family':'DejaVu Sans','hatch.color':'#888888'})
    w=run();o=np.argsort(L.SIG,kind='stable');sd=L.SIG[o];pct=100*w[o]
    cols=[RED if s>.25 else (GREY if s<.17 else LG) for s in sd]
    f,(a,g)=plt.subplots(2,1,figsize=(5.2,4.3),gridspec_kw=dict(height_ratios=[3,.62],hspace=.08),sharex=True)
    b=a.bar(range(8),pct,color=cols,width=.82)
    a.axhline(12.5,color='k',ls=':',lw=1.5);a.text(-.45,13.3,'fair share 12.5%',ha='left',fontsize=13)
    for r,v in zip(b,pct):a.text(r.get_x()+r.get_width()/2,v+.5,f'{v:.0f}',ha='center',fontsize=13)
    a.set_ylabel('% of runs it wins',fontsize=14);a.set_ylim(0,25)
    a.set_title('Simulated: 8 equally good ways to bin $\\theta$\n($\\theta$ uniform on 8 states, N = 240)',fontsize=12,color=GREY)
    [a.spines[s].set_visible(False) for s in ('top','right')];a.tick_params(axis='x',length=0)
    BIN=['#1f4e79','#e8a33d','#5aa469','#8e5ea2']
    for i,k in enumerate(o):
        for st in range(L.T):
            row=L.P[k,st];c,r=st%4,st//4
            x0=i-.4+c*.2;y0=1-(r+1)*.5
            if row.max()==1:g.add_patch(Rectangle((x0,y0),.2,.5,fc=BIN[int(row.argmax())],ec='white',lw=1))
            else:g.add_patch(Rectangle((x0,y0),.2,.5,fc='white',ec='#888888',lw=.6,hatch='////'))
    g.set_xlim(-.6,7.6);g.set_ylim(0,1);g.set_yticks([]);[g.spines[s].set_visible(False) for s in ('top','right','left','bottom')]
    g.set_xticks([0,7]);g.set_xticklabels(['steadiest','noisiest'],fontsize=13);g.tick_params(axis='x',length=0)
    g.set_xlabel('8 states of $\\theta$ per experiment: same color = same answer, striped = random',fontsize=10.5,color=GREY)
    f.savefig(os.path.join(out,'f_lucky.png'),dpi=200,bbox_inches='tight');plt.close();print('lucky winners %:',pct.round(1))
if __name__=='__main__':
    out=os.path.join(HERE,'figures');os.makedirs(out,exist_ok=True);make(out)
