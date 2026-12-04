"""Figures and formula images for the Rutgers-theme deck. Reviewed copy; writes only figures_reviewed. Run from the repository root:
    python presentation/make_rutgers_reviewed_figures.py
Writes PNG files to presentation/figures/. The Exp 20 bar chart is computed from the
four aggregate gains in results/20_fixed_class/confirmation.json and the mean zero-radius regret (0.004586)."""
import os,json
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"figures_reviewed");os.makedirs(OUT,exist_ok=True)
import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,FancyArrowPatch
RED='#CC0033';GREY='#5F6A72';LG='#C8CDD1'
plt.rcParams.update({'font.size':15,'font.family':'DejaVu Sans','mathtext.fontset':'cm'})
# 1 KL ball
f,a=plt.subplots(figsize=(5.2,4.6));a.set_aspect('equal');a.axis('off')
a.add_patch(Circle((0,0),1,fc='#FBE9ED',ec=RED,lw=2.5))
pts=np.array([[-.55,.45],[.5,.6],[-.6,-.35],[.1,-.75],[.3,.8],[-.15,.78]])
a.scatter(pts[:,0],pts[:,1],s=45,c=GREY,zorder=3);a.scatter([0],[0],s=170,c=RED,zorder=4)
a.text(.09,.1,'our prior $p$',color=RED,fontsize=17);a.text(pts[0,0]+.08,pts[0,1]-.03,'another prior $q$',color=GREY,fontsize=13)
a.annotate('',xy=(0.707,-0.707),xytext=(0,0),arrowprops=dict(arrowstyle='<->',color='k',lw=1.6));a.text(.2,-.5,r'radius $\varepsilon$',fontsize=17,ha='right')
a.text(0,1.13,r'all priors with $\mathrm{KL}(q\,\|\,p)\leq\varepsilon$',ha='center',fontsize=15)
a.set_xlim(-1.25,1.25);a.set_ylim(-1.15,1.3);f.savefig(os.path.join(OUT,'f_ball.png'),dpi=200,bbox_inches='tight');plt.close()
# 2 lucky overestimate
x=np.linspace(-1.2,3.2,600);g=lambda m,s:np.exp(-.5*((x-m)/s)**2)/(s*np.sqrt(2*np.pi))
f,a=plt.subplots(figsize=(6.2,4.1))
a.plot(x,g(1.0,.22),color=GREY,lw=2.5);a.fill_between(x,g(1.0,.22),color=LG,alpha=.6)
a.plot(x,g(.8,.75),color=RED,lw=2.5);a.fill_between(x,g(.8,.75),where=x>1.35,color=RED,alpha=.3)
a.axvline(1.0,color=GREY,ls=':',lw=1.5);a.axvline(.8,color=RED,ls=':',lw=1.5)
a.text(1.3,1.72,'steady experiment\n(truly better)',color=GREY,fontsize=13,va='top');a.text(-1.15,.62,'noisy experiment\n(truly worse)',color=RED,fontsize=13)
a.annotate('lucky high scores:\nthe noisy one wins',xy=(1.75,.2),xytext=(1.75,.95),color=RED,fontsize=12.5,ha='left',arrowprops=dict(arrowstyle='->',color=RED))
a.set_title('Illustration, not experiment data',fontsize=11,color=GREY);a.set_xlabel('estimated score of an experiment');a.set_yticks([]);[a.spines[s].set_visible(False) for s in ('top','right','left')]
f.savefig(os.path.join(OUT,'f_lucky.png'),dpi=200,bbox_inches='tight');plt.close()
# 3 A vs B
f,a=plt.subplots(figsize=(5.6,4.2));rng=np.random.default_rng(5)
ya=1.07+rng.normal(0,.28,14);a.scatter(np.full(14,0)+rng.uniform(-.12,.12,14),ya,c=RED,s=45,alpha=.75)
a.hlines(ya.mean(),-.3,.3,color=RED,lw=3);a.hlines(ya.mean()-.3,-.3,.3,color=RED,lw=3,ls='--')
a.annotate('',xy=(.42,ya.mean()-.3),xytext=(.42,ya.mean()),arrowprops=dict(arrowstyle='->',color=RED,lw=2));a.text(.47,ya.mean()-.2,'radius\npenalty',color=RED,fontsize=12.5)
a.scatter(np.full(14,1.6)+rng.uniform(-.12,.12,14),np.full(14,.69),c=GREY,s=45,alpha=.75);a.hlines(.69,1.3,1.9,color=GREY,lw=3)
a.text(1.6,.5,'no penalty:\nscore unchanged',color=GREY,fontsize=12.5,ha='center',va='top')
a.set_title('Illustration, not experiment data',fontsize=11,color=GREY);a.set_xticks([0,1.6]);a.set_xticklabels(['Experiment A\nbetter on average,\nnoisy scores','Experiment B\nworse on average,\nsteady scores']);a.set_ylabel('information score');a.set_xlim(-.6,2.4);a.set_ylim(.2,1.75)
[a.spines[s].set_visible(False) for s in ('top','right')];f.savefig(os.path.join(OUT,'f_ab.png'),dpi=200,bbox_inches='tight');plt.close()
# 4 Exp 20 regret relative to zero radius
RESULT_PATH=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"results","20_fixed_class","confirmation.json")
with open(RESULT_PATH) as stream: result=json.load(stream)
reg0=float(np.mean([c['zero_regret'] for c in result['cells']]))
g={key:value['gain'] for key,value in result['primary'].items()}
vals=[100*(reg0-g['zero'])/reg0,100]+[100*(reg0-g['zero']+g[key])/reg0 for key in ['fixed 0.01','fixed 0.05','fixed 0.2']]
labs=['plug-in rule\n'+r'$\varepsilon\leq1/(2N)$','zero\nradius','fixed\n0.01','fixed\n0.05','fixed\n0.2']
with open(os.path.join(OUT,'exp20_chart_values.json'),'w') as stream:
    json.dump({'source':'results/20_fixed_class/confirmation.json','mean_zero_regret':reg0,'normalized_regrets':vals,'labels':labs},stream,indent=2)
f,a=plt.subplots(figsize=(6.4,4.3));b=a.bar(labs,vals,color=[RED,GREY,LG,LG,LG]);a.axhline(100,color='k',lw=1,ls=':')
for r,v in zip(b,vals):a.text(r.get_x()+r.get_width()/2,v+3,(f'{v:.1f}' if v<100 else f'{v:.0f}'),ha='center',fontsize=14)
a.set_ylabel('selection regret\n(zero radius = 100)');a.set_ylim(0,245);[a.spines[s].set_visible(False) for s in ('top','right')]
a.set_title('Lower is better',fontsize=13,color=GREY);f.savefig(os.path.join(OUT,'f_exp20.png'),dpi=200,bbox_inches='tight');plt.close();print([round(v,1) for v in vals])
# formulas
def formula(tex,name,fs=26,w=9):
    f=plt.figure(figsize=(w,.9));f.text(.02,.5,tex,ha='left',va='center',fontsize=fs);f.savefig(os.path.join(OUT,name),dpi=200,bbox_inches='tight',pad_inches=.06);plt.close()
formula(r'$\mathrm{Consistency:}\quad I(p,\hat\xi_N)\ \longrightarrow\ \max_{\xi}\,I(p,\xi)$','m_cons.png')
formula(r'$\mathbb{E}I(p,\hat\xi_{\rm rule})>\mathbb{E}I(p,\hat\xi_c),\quad c\in\{0,.01,.05,.2\}$','m_ben.png',fs=24)
formula(r'$\mathrm{EIG:}\quad I(p,\xi)=\mathbb{E}_{\theta\sim p}\,[\,d(\theta,\xi)\,]$','m_eig.png')
formula(r'$\mathrm{Robust\ EIG:}\quad I_\varepsilon(p,\xi)=\min_{\mathrm{KL}(q\|p)\,\leq\,\varepsilon}\ \mathbb{E}_{\theta\sim q}\,[\,d(\theta,\xi)\,]$','m_reig.png')
formula(r'$\mathrm{score}_A(\varepsilon)\ \leq\ \bar d_A\qquad\quad \mathrm{score}_B(\varepsilon)\ =\ \bar d_B$','m_ab.png')
formula(r'$\varepsilon_N=\widehat\lambda^2/(2N),\quad0\leq\widehat\lambda\leq1$','m_rule.png')
formula(r'$\mathrm{regret}\ \leq\ 2R\sqrt{\dfrac{\log(2K/\delta)}{2N}}\ +\ R\sqrt{\dfrac{\varepsilon_N}{2}}\ +\ \mathrm{numerical\ error}$','m_bound.png')

# 5 drug-model (Exp 23) figure, large labels, read from the saved results
import json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open(os.path.join(ROOT,'results','23_pk_discrepancy','summary.json')))['results']
rows=[('plugin','our rule'),('fixed 0.01','fixed 0.01'),('fixed 0.05','fixed 0.05'),('fixed 0.2','fixed 0.2')]
f,axs=plt.subplots(1,2,figsize=(11,3.9),sharex=True,sharey=True)
for a,r in zip(axs,S):
    reg=r['summary']['zero']['regret'];v=[100*r['summary'][k]['gain_vs_zero']/reg for k,_ in rows];e=[196*r['summary'][k]['se']/reg for k,_ in rows]
    y=range(len(rows))[::-1];a.barh(list(y),v,xerr=e,color=[RED,LG,LG,LG],error_kw=dict(ecolor=GREY,capsize=4,lw=1.5),height=.62)
    for yy,vv,ee in zip(y,v,e):a.text(vv+ee+1.5,yy,f'{vv:.0f}%',va='center',fontsize=15)
    a.set_yticks(list(y));a.set_yticklabels([l for _,l in rows],fontsize=16);a.set_title(f"N = {r['N']} outer samples",fontsize=16)
    a.set_xlim(0,82);a.set_xlabel('less regret than zero radius (%)',fontsize=15);[a.spines[s].set_visible(False) for s in ('top','right')]
f.tight_layout();f.savefig(os.path.join(OUT,'f_pk.png'),dpi=200,bbox_inches='tight');plt.close()
