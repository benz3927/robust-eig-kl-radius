"""Slide 2 figure: the drug model from Go & Isaac (2022), Appendix A.4.
Top: drug level over time for 40 patients drawn from the prior (simulated).
Bottom: reference EIG of each blood-draw time, read from results/22_pharmacokinetic_transfer/summary.json.
Run: python presentation/figure_pk_example.py"""
import os,json,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
RED='#CC0033';GREY='#5F6A72';LG='#C8CDD1'
LOG_MEAN=np.array([.1,np.log(.1),np.log(20.)]);LOG_SD=np.sqrt(.05)
def prior(rng,n):
    z=rng.normal(LOG_MEAN,LOG_SD,(n,3));bad=z[:,0]<=z[:,1]
    while bad.any():z[bad]=rng.normal(LOG_MEAN,LOG_SD,(bad.sum(),3));bad=z[:,0]<=z[:,1]
    return np.exp(z)
def level(th,t):
    ka,ke,v=th.T[:,:,None];return 400/v*ka/(ka-ke)*(np.exp(-ke*t)-np.exp(-ka*t))
def make(out,summary):
    s=json.load(open(summary));T=np.array(s['design_times']);E=np.array(s['reference13'])
    plt.rcParams.update({'font.size':14,'font.family':'DejaVu Sans'})
    f,(a,b)=plt.subplots(2,1,figsize=(5.6,5.6),gridspec_kw=dict(height_ratios=[1.2,1],hspace=.6))
    t=np.linspace(0,24,400);th=prior(np.random.default_rng(20261206),40)
    for c in level(th,t):a.plot(t,c,color=GREY,lw=1,alpha=.45)
    a.set_ylabel('drug level');a.set_xlabel('hours after the dose',fontsize=12.5);a.set_xticks([0,4,8,12,16,20,24]);a.set_title('Each line is one patient drawn from our prior $p$ (40 shown).\nMeasured level: $y\\sim\\mathcal{N}(c(t),\\,0.01c(t)^2+0.1)$, with $c(t)$ the patient\'s curve',fontsize=12)
    for x in T:a.axvline(x,color=LG,lw=.8,zorder=0)
    [a.spines[k].set_visible(False) for k in ('top','right')]
    best=int(np.argmax(E));cols=[RED if i==best else LG for i in range(len(T))]
    X=np.arange(len(T));b.bar(X,E,width=.75,color=cols);b.set_ylim(0,1.4);b.set_ylabel('EIG (nats)')
    b.text(X[best],E[best]+.03,f'best: {T[best]:g} h',ha='center',va='bottom',color=RED,fontsize=13)
    b.set_xlabel('when we take the blood sample (hours)',fontsize=12.5);b.set_xticks(X);b.set_xticklabels([f'{x:g}' for x in T],fontsize=11)
    b.set_title('True EIG of each sampling time (average over all possible patients)',fontsize=12,color='k')
    [b.spines[k].set_visible(False) for k in ('top','right')]
    f.savefig(os.path.join(out,'f_pk_example.png'),dpi=400,bbox_inches='tight');plt.close()
    print('best time',T[best],'EIG',E.round(3))
if __name__=='__main__':
    out=os.path.join(HERE,'figures');os.makedirs(out,exist_ok=True)
    make(out,os.path.join(ROOT,'results/22_pharmacokinetic_transfer/summary.json'))
