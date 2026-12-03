"""Build the 12-slide Rutgers-theme deck. Run from the repository root:
    python presentation/make_rutgers_figures.py
    python presentation/build_rutgers_deck.py
Needs python-pptx, Pillow, matplotlib. Inputs: presentation/rutgers_template.pptx,
presentation/speaker_notes.json (one note per slide, in slide order), presentation/figures/.
Output: presentation/output/Q01_Final_Project.pptx"""
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor
import copy
RED=RGBColor(0xCC,0x00,0x33);DARK=RGBColor(0x22,0x22,0x22)
import os,json
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);FIG=os.path.join(HERE,'figures')
notes=json.load(open(os.path.join(HERE,'speaker_notes.json')))
p=Presentation(os.path.join(HERE,'rutgers_template.pptx'));lst=p.slides._sldIdLst
FOOT_EL=copy.deepcopy([x for x in p.slides[1].placeholders if x.placeholder_format.idx==3][0]._element)
EXTRA=[copy.deepcopy(x._element) for x in p.slides[1].shapes if x.is_placeholder and x.placeholder_format.type is not None and 'SLIDE_NUMBER' in str(x.placeholder_format.type)]
for el in list(lst)[1:]:
    p.part.drop_rel(el.rId);lst.remove(el)
FOOT='Wei · Zheng · Zhao · Data Mining · Q01'
# ---- title slide
s=p.slides[0]
for ph in s.placeholders:
    i=ph.placeholder_format.idx
    if i==0:ph.text_frame.text='Calibrating the KL radius'
    elif i==1:ph.text_frame.text='Robust expected information gain: when does the radius help?'
    elif i==10:ph.text_frame.text='Shangqing Wei · Jiawei Zheng · Benjamin Zhao · Data Mining (16:960:588) · Q01 · Fall 2026'
s.notes_slide.notes_text_frame.text=notes[0]
_ni=[0]
def NEXTNOTE():
    _ni[0]+=1;return notes[_ni[0]]
L=p.slide_layouts[3]
def setp(par,text,size,bold=None,level=0,color=None):
    par.level=level;par.space_after=Pt(10);r=par.add_run();r.text=text;r.font.size=Pt(size)
    if level==0:
        from pptx.oxml.ns import qn
        pPr=par._p.get_or_add_pPr();pPr.set('marL','0');pPr.set('indent','0')
        for ch in list(pPr):
            if ch.tag in (qn('a:buChar'),qn('a:buAutoNum'),qn('a:buNone')):pPr.remove(ch)
        from lxml import etree
        pPr.append(etree.SubElement(pPr,qn('a:buNone')))
    if bold is not None:r.font.bold=bold
    if color is not None:r.font.color.rgb=color
from PIL import Image
def slide(title,kicker,lead=None,bullets=(),closing=None,table=None,picture=None,note='',lead_bold=False,bsize=24,side=None,formula=None):
    s=p.slides.add_slide(L);ph={x.placeholder_format.idx:x for x in s.placeholders}
    ph[0].text_frame.text=title;ph[34].text_frame.text=kicker
    fe=copy.deepcopy(FOOT_EL);s.shapes._spTree.append(fe)
    for e in EXTRA:s.shapes._spTree.append(copy.deepcopy(e))
    [x for x in s.placeholders if x.placeholder_format.idx==3][0].text_frame.text=FOOT
    body=ph[10];top=1750000;LEFT=731520;colw=10698480
    if side:
        path,w=side;iw,ih=Image.open(path).size;h=int(w*ih/iw);colw=10698480-w-350000
        s.shapes.add_picture(path,Emu(LEFT+colw+350000),Emu(1700000+max(0,(4300000-h)//2)),Emu(w),Emu(h))
    for path,hh in (formula or []):
        iw,ih=Image.open(path).size;w=int(hh*iw/ih)
        if w>colw:w=colw;hh=int(w*ih/iw)
        s.shapes.add_picture(path,Emu(LEFT+150000),Emu(top),Emu(w),Emu(hh));top+=hh+200000
    if formula:top+=80000
    if table:
        rows,widths=table;n=len(rows);h=Emu(440000*n)
        g=s.shapes.add_table(n,len(rows[0]),Emu(LEFT),Emu(top),Emu(sum(widths)),h);t=g.table
        for c,wd in enumerate(widths):t.columns[c].width=Emu(wd)
        for r,row in enumerate(rows):
            for c,val in enumerate(row):
                cell=t.cell(r,c);cell.text='';par=cell.text_frame.paragraphs[0];run=par.add_run();run.text=val;run.font.size=Pt(18 if side else 20);run.font.bold=(r==0)
                run.font.color.rgb=RGBColor(255,255,255) if r==0 else DARK
                cell.fill.solid();cell.fill.fore_color.rgb=RED if r==0 else (RGBColor(0xF5,0xF5,0xF5) if r%2 else RGBColor(255,255,255))
        top+=440000*n+300000
    if picture:
        path,w,h=picture;s.shapes.add_picture(path,Emu((12192000-w)//2),Emu(top),Emu(w),Emu(h));top+=h+150000
    body.left,body.top,body.width,body.height=Emu(LEFT),Emu(top),Emu(colw),Emu(6250000-top)
    tf=body.text_frame;first=True
    def nxt():
        nonlocal first
        if first:first=False;return tf.paragraphs[0]
        return tf.add_paragraph()
    if lead:setp(nxt(),lead,bsize+1,bold=lead_bold,color=DARK)
    for b in bullets:setp(nxt(),b,bsize,level=1,color=DARK)
    if closing:setp(nxt(),closing,bsize,bold=True,color=RED)
    s.notes_slide.notes_text_frame.text=note
    return s
slide('What Q01 asks','The question',lead='Choose the radius ε from simulations, so that:',formula=[(os.path.join(FIG,'m_cons.png'),640000),(os.path.join(FIG,'m_ben.png'),500000)],bullets=['ξ̂ = the experiment the method picks. I(p, ξ) = its true information gain.','Consistency holds as the budget N grows. Benefit is at equal cost.','Only simulations from the model may be used.'],closing='ε is a tuning parameter, like the penalty in ridge regression. How do we tune it?',bsize=22,note=NEXTNOTE())
slide('EIG and the robust score','Background',formula=[(os.path.join(FIG,'m_eig.png'),470000),(os.path.join(FIG,'m_reig.png'),560000)],side=(os.path.join(FIG,'f_ball.png'),3700000),bullets=['EIG: expected learning about the unknown parameter θ.','Robust EIG: the worst case over priors near ours.','ε = 0 is plain EIG. Large ε is too cautious.'],closing='Go & Isaac (2022) leave the choice of ε open.',bsize=22,note=NEXTNOTE())
slide('AI-assisted research','How we worked',bullets=['Generate: AI wrote the code, proofs and drafts.','Check: against the paper, known answers, and a second AI.','Refine: fix or drop the claim. Keep the failed attempts.','Plan first: key tests had a written plan before the run.'],closing='Caught: a wrong definition, overclaims, and a bound that was not a bound.',note=NEXTNOTE())
slide('First rule: the planned test failed','Exp 15',table=([['Our first rule against','Mean gain (nats)','One-sided z'],['ε = 0','+0.000053','5.29'],['fixed ε = 0.01','+0.000008','0.91'],['fixed ε = 0.05','+0.000095','6.04'],['fixed ε = 0.2','+0.000663','27.26']],[4400000,3100000,3100000]),bullets=['Needed all four to pass (z > 1.645). Fixed 0.01 did not.'],closing='Not confirmed. We kept the result and asked why.',bsize=22,note=NEXTNOTE())
slide('No ε helps on every problem','Proposition 12',side=(os.path.join(FIG,'f_ab.png'),4700000),lead='A simple example with two experiments:',formula=[(os.path.join(FIG,'m_ab.png'),520000)],bullets=['A is better, but its scores are noisy.','B is worse, but its scores never change.','ε penalizes noise, so it can only hurt A.'],closing='Here every ε > 0 is useless or harmful.',bsize=22,note=NEXTNOTE())
slide('Why a small ε can help','The idea',side=(os.path.join(FIG,'f_lucky.png'),4900000),formula=[(os.path.join(FIG,'m_rule.png'),760000)],bullets=['The top score is often a lucky overestimate.','Penalizing noisy scores corrects that.','The penalty shrinks as samples N grow.'],closing='Our rule: ε at most 1/(2N), and usually equal to it.',bsize=22,note=NEXTNOTE())
slide('Our rule is consistent','Proposition 13',formula=[(os.path.join(FIG,'m_bound.png'),1000000)],bullets=['K experiments, scores in a range of length R, probability at least 1 − δ.','With ε at most 1/(2N), every term goes to 0 as N grows.'],closing='So the chosen experiment approaches the best one.',note=NEXTNOTE())
slide('Main test: a small benefit','Exp 20',side=(os.path.join(FIG,'f_exp20.png'),4700000),table=([['Our rule against','Gain (nats)','z'],['ε = 0','+0.000115','6.5'],['fixed 0.01','+0.000635','29.3'],['fixed 0.05','+0.002795','80.4'],['fixed 0.2','+0.005709','128.7']],[2500000,1900000,1300000]),bullets=['72,000 simulated problems with known answers.','Same traces; stated likelihood-cost convention.'],closing='2.5% lower mean regret on this fixed mixture.',bsize=20,note=NEXTNOTE())
W=8600000;slide('A real model: a mixed result','Application (exploratory)',picture=(os.path.join(FIG,'f_pk.png'),W,int(W*Image.open(os.path.join(FIG,'f_pk.png')).size[1]/Image.open(os.path.join(FIG,'f_pk.png')).size[0])),bullets=['Drug model from the original paper: our rule gives 21–27% less regret than ε = 0.','But fixed ε did better than our rule. Bars show 95% intervals.'],bsize=20,note=NEXTNOTE())
slide('What we can claim','Conclusion',bullets=['Proved: no ε helps on every problem.','Proved: any ε up to 1/(2N) is consistent.','Experiment: a small gain on one class of problems.','Drug-model pilot: a radius helps, but fixed choices do better.'],closing='A restricted answer to Q01. Choosing ε on a new problem is still open.',note=NEXTNOTE())
slide('References and code','References',bullets=['Go & Isaac (2022): robust EIG and ambiguity sets','Foster et al. (2020): upper and lower EIG estimators','Duchi, Glynn & Namkoong (2021): calibrating robust optimization','Smith & Winkler (2006): the optimizer’s curse','Blog: benz3927.github.io/robust-eig-kl-radius','Code: github.com/benz3927/robust-eig-kl-radius'],bsize=22,note=NEXTNOTE())
p.save(os.path.join(HERE,'output','Q01_Final_Project.pptx'));print(len(p.slides))
