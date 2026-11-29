"""Run the frozen Exp 20 exactly once; preserve per-cell outputs and provenance."""
from pathlib import Path
import concurrent.futures as cf
import datetime, hashlib, json, math, subprocess, sys
from scipy.stats import norm
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/20_fixed_class'
FILES=['research/q01_plan_exp20.md','experiments/20_fixed_class_cell.py','experiments/20_fixed_class.py','experiments/19_run.py','experiments/local_class_18.py','src/q01_selection.py']
def hashes():return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in FILES}
def save(p,o):p.write_text(json.dumps(o,indent=2,allow_nan=False)+'\n')
def aggregate(cells,key):
    m=sum(c['rule_minus'][key]['gain'] for c in cells)/len(cells)
    se=math.sqrt(sum(c['rule_minus'][key]['se']**2 for c in cells))/len(cells)
    z=m/se if se>0 else None
    return dict(gain=m,se=se,z=z,one_sided_p=float(norm.sf(z)) if z is not None else None,normal95=[m-1.96*se,m+1.96*se])
def cell(task):
    i,n,tau=task;count=10000 if n==240 else 8000
    cmd=[sys.executable,str(ROOT/'experiments/20_fixed_class_cell.py'),'20261212',str(count),str(n),repr(tau),str(i)]
    with (OUT/f'cell_{i}.json').open('x') as stdout,(OUT/f'cell_{i}.stderr.txt').open('x') as stderr:
        p=subprocess.run(cmd,cwd=ROOT,stdout=stdout,stderr=stderr)
    if p.returncode:raise RuntimeError(f'cell {i} failed, exit {p.returncode}; no restart')
    r=json.loads((OUT/f'cell_{i}.json').read_text());print(f'completed cell {i}: N={n}, tau={tau}, gain_vs_zero={r["rule_minus"]["zero"]["gain"]:.9f}',flush=True)
    return r
if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    manifest=dict(status='running',started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),seed=20261212,input_sha256=hashes(),source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),workers=4)
    with (OUT/'manifest.json').open('x') as f:json.dump(manifest,f,indent=2)
    try:
        tasks=[(i,n,t) for i,(n,t) in enumerate((n,t) for n in [240,480] for t in [.0086,.0121,.0172,.0243])]
        with cf.ThreadPoolExecutor(max_workers=4) as pool:cells=sorted(pool.map(cell,tasks),key=lambda c:c['cell_index'])
        assert hashes()==manifest['input_sha256'],'frozen input changed during execution'
        keys=['zero','fixed 0.01','fixed 0.05','fixed 0.2']
        primary={k:aggregate(cells,k) for k in keys}
        verdict='CONFIRMED' if all(v['z'] is not None and v['z']>1.645 for v in primary.values()) else 'NOT CONFIRMED'
        result=dict(verdict=verdict,primary=primary,cells=cells,per_budget={str(n):{k:aggregate([c for c in cells if c['N']==n],k) for k in keys} for n in [240,480]},secondary_rule_minus_schedule=aggregate(cells,'schedule 1/(2N)'),joint_normal_IUT_p=max(v['one_sided_p'] for v in primary.values()),weights='1/8 per cell; fixed mixture 1/4 per tau; 1/2 per budget',cost_scope='Reference protocol count, not actual cached-table likelihood calls; zero extra per-instance calibration queries')
        save(OUT/'confirmation.json',result)
        manifest.update(status='completed',verdict=verdict,finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),output_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.glob('cell_*.json'))+[OUT/'confirmation.json']})
        save(OUT/'manifest.json',manifest);print(verdict,flush=True)
    except BaseException as e:
        manifest.update(status='failed',error=repr(e));save(OUT/'manifest.json',manifest);raise
