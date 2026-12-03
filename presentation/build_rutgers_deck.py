from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor
import copy
RED=RGBColor(0xCC,0x00,0x33);DARK=RGBColor(0x22,0x22,0x22)
q=Presentation('q.pptx');notes=[s.notes_slide.notes_text_frame.text if s.has_notes_slide else '' for s in q.slides]
p=Presentation('ru.pptx');lst=p.slides._sldIdLst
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
def slide(title,kicker,lead=None,bullets=(),closing=None,table=None,picture=None,note='',lead_bold=False,bsize=24):
    s=p.slides.add_slide(L);ph={x.placeholder_format.idx:x for x in s.placeholders}
    ph[0].text_frame.text=title;ph[34].text_frame.text=kicker
    fe=copy.deepcopy(FOOT_EL);s.shapes._spTree.append(fe)
    for e in EXTRA:s.shapes._spTree.append(copy.deepcopy(e))
    [x for x in s.placeholders if x.placeholder_format.idx==3][0].text_frame.text=FOOT
    body=ph[10];top=1750000
    if table:
        rows,widths=table;n=len(rows);h=Emu(440000*n)
        g=s.shapes.add_table(n,len(rows[0]),Emu(731520),Emu(top),Emu(sum(widths)),h);t=g.table
        tblPr=g._element.graphic.graphicData.tbl.tblPr
        for c,wd in enumerate(widths):t.columns[c].width=Emu(wd)
        for r,row in enumerate(rows):
            for c,val in enumerate(row):
                cell=t.cell(r,c);cell.text='';par=cell.text_frame.paragraphs[0];run=par.add_run();run.text=val;run.font.size=Pt(20);run.font.bold=(r==0)
                run.font.color.rgb=RGBColor(255,255,255) if r==0 else DARK
                cell.fill.solid();cell.fill.fore_color.rgb=RED if r==0 else (RGBColor(0xF5,0xF5,0xF5) if r%2 else RGBColor(255,255,255))
        top+=440000*n+300000
    if picture:
        path,w,h=picture;s.shapes.add_picture(path,Emu((12192000-w)//2),Emu(top),Emu(w),Emu(h));top+=h+150000
    body.left,body.top,body.width,body.height=Emu(731520),Emu(top),Emu(10698480),Emu(6250000-top)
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
slide('What Q01 asks','The question',lead='Choose the KL radius ε from simulations so that two things hold:',bullets=['Consistency: as the budget grows, the chosen experiment loses no nominal information.','Benefit: on some class of problems and budgets, it beats ε = 0 and fixed ε at the same cost.','The rule may use only simulations from the nominal model. Exact answers are for checking only.'],closing='Both parts are required. A benefit on every problem is not required.',note=notes[1])
slide('EIG and the robust score','Background',bullets=['EIG: how much an experiment is expected to teach us, on average under our prior p.','d(θ, ξ) = KL[ p(y | θ, ξ) || p(y | ξ) ], and EIG is the average of d under p.','Robust EIG (Go & Isaac 2022): the worst case of an approximation of EIG over priors q with KL(q || p) ≤ ε.','ε is the radius. ε = 0 gives plain EIG. A large ε makes every experiment look bad.'],closing='The paper does not say how to choose ε.',note=notes[2])
slide('AI-assisted research','How we worked',bullets=['Generate: Claude and Codex wrote the code, the proofs and the first drafts.','Check: definitions against the paper, known closed forms, a second AI, and new-seed experiments.','Refine: when a check failed we changed the claim, and we kept the failed attempts and the AI log.','For key tests we wrote the plan before the run.'],closing='Caught: a wrong definition, overclaims, unequal-cost comparisons, and a bound that was not a bound.',note=notes[3])
slide('No radius helps on every problem','Proposition 12',bullets=['Design A is truly better, but its information scores vary from sample to sample.','Design B is worse, and its scores are all equal.','A radius can only lower A’s score. It cannot change B’s score.','So any change of choice goes from A to B, and loses information.'],closing='A benefit result must name its class of problems.',note=notes[4])
slide('The planned test that failed','Exp 15',table=([['Rule compared with','Mean gain (nats)','One-sided z'],['Zero radius','+0.000053','5.29'],['Fixed radius 0.01','+0.000008','0.91'],['Fixed radius 0.05','+0.000095','6.04'],['Fixed radius 0.2','+0.000663','27.26']],[4400000,3100000,3100000]),bullets=['The plan needed all four comparisons to pass (z > 1.645). Fixed 0.01 did not.','Verdict: not confirmed. We kept the result and asked why it failed.'],note=notes[5])
slide('Why a small radius can help, and our rule','The idea',lead='The highest noisy score is often a lucky overestimate. A small radius penalizes noisy scores and can correct that.',bullets=['Use one radius for all designs, and let it shrink as the number of samples N grows.','Rule: ε = λ² / (2N), with λ ≤ 1 estimated from the scores.','Choose the design with the largest robust score.'],closing='In practice the rule equals the simple schedule ε = 1/(2N).',note=notes[6])
slide('Consistency for the rule we tested','Proposition 13',lead='Regret ≤ 2 × estimation error + radius penalty + numerical error',lead_bold=True,bullets=['Assumes a finite set of designs and bounded, unbiased score terms.','Holds for any data-chosen ε up to 1/(2N).','All three terms go to zero, so the chosen design approaches the best one.'],closing='Proved for exact-evidence scores. It does not cover the biased estimator in the application test.',note=notes[7])
slide('Main test: a small benefit on one class','Exp 20',table=([['Rule compared with','Mean gain (nats)','One-sided z'],['Zero radius','+0.000115','6.53'],['Fixed radius 0.01','+0.000635','29.26'],['Fixed radius 0.05','+0.002795','80.37'],['Fixed radius 0.2','+0.005709','128.66']],[4400000,3100000,3100000]),bullets=['One fixed class, two budgets (N = 240 and 480), 72,000 simulated problems, same cost for all rules.','About 2.5% less selection regret than zero radius. No gain over the simple schedule.'],bsize=20,note=notes[8])
W=6700000;slide('A real model: a mixed result','Application (exploratory)',picture=('pk.png',W,int(W*828/1800)),bullets=['Pharmacokinetic model from Go & Isaac: our rule gives 21–27% less regret than zero radius.','Fixed radii gained more here. On random model families our rule often lost.'],bsize=20,note=notes[9])
slide('What we can claim','Conclusion',bullets=['Proved: no radius rule helps on every problem.','Proved: a shrinking radius, ε up to 1/(2N), is consistent.','Experiment: it gives a small gain over zero and fixed radii on one constructed class.','On a real model a radius helps more, but our rule does not choose it well.'],closing='A restricted answer to Q01. Choosing ε reliably on a new problem is still open, and the proofs still need expert review.',note=notes[10])
slide('References and code','References',bullets=['Go & Isaac (2022): robust EIG and ambiguity sets','Foster et al. (2020): upper and lower EIG estimators','Duchi, Glynn & Namkoong (2021): calibration of robust optimization','Huan, Jagalur & Marzouk (2026 revision): survey of optimal experimental design','Smith & Winkler (2006): the optimizer’s curse','Blog: benz3927.github.io/robust-eig-kl-radius','Code: github.com/benz3927/robust-eig-kl-radius'],bsize=22,note=notes[11])
p.save('Q01_Final_Project.pptx');print(len(p.slides))
