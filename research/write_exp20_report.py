"""Integrate the one Exp 20 result into the local blog and research record."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'results/20_fixed_class';r=json.loads((out/'confirmation.json').read_text());review=json.loads((out/'independent_review.json').read_text())
rows='\n'.join(f'<tr><td>{name}</td><td>{v["gain"]:+.7f}</td><td>{v["z"]:.2f}</td><td>[{v["normal95"][0]:+.7f}, {v["normal95"][1]:+.7f}]</td></tr>' for name,v in r['primary'].items())
per='\n'.join(f'<tr><td>{n}</td><td>{v["zero"]["gain"]:+.7f}</td><td>{v["zero"]["z"]:.2f}</td></tr>' for n,v in r['per_budget'].items())
section=f'''<h3 id="s5-11">5.11 One fixed class at both budgets: Exp 20</h3>
<p><strong>Prospective result: {r['verdict']}.</strong> The earlier local family changed with the budget.
Here one fixed distribution over problems is used at both $N=240$ and $N=480$: an equal mixture of four
EIG-perturbation standard deviations $\\tau\\in\\{{0.0086,0.0121,0.0172,0.0243\\}}$.
For each draw, channel construction clips and interpolates the target; assessment uses the exact EIG of the
<em>realized channel</em>, never the unclipped target. The same historical plug-in rule and fixed radii are used.
There are 10,000 instances per difficulty at $N=240$ and 8,000 at $N=480$, totaling {review['instances']:,} instances.</p>
<p>The plan's decimal difficulty values, rounding clarification, independent cell streams and realized-EIG correction
were locally frozen before any samples, with file hashes in <code>results/20_fixed_class/manifest.json</code>.
This was not externally registered or committed before execution. Only one run was made. No pilot was run on this
exact fixed-mixture experiment, but its component difficulties derive from earlier exploratory work.
The primary claim averages the four difficulty levels equally and the two budgets equally.</p>
<div class="table-scroll"><table><tr><th>Rule compared with</th><th>Mean selected-EIG gain (nats)</th><th>One-sided z</th><th>Marginal normal 95% interval</th></tr>
{rows}
</table></div>
<p>The prespecified joint criterion requires all four one-sided $z&gt;1.645$.
The maximum component one-sided p-value is {r['joint_normal_IUT_p']:.4g}.
This is an intersection-union test of the single claim that all four average gains are positive;
the displayed intervals are marginal, not simultaneous. The sampling-normal approximation is an assumption of
this statistical assessment. No comparator or cell was dropped after observing results.</p>
<div class="table-scroll"><table><tr><th>Outer budget</th><th>Fixed-mixture gain over zero (nats)</th><th>One-sided z</th></tr>
{per}
</table></div>
<figure><img src="figures/20_fixed_class.png" alt="Per-difficulty and mixture-average selected-EIG gains over zero radius at both budgets, with marginal 95 percent intervals."><figcaption>
Figure: gains over zero radius within the same fixed class. Individual cells can remain inconclusive even when
the preplanned mixture average is positive.</figcaption></figure>
<p>Clipped designs observed: {review['clipped_designs']}; maximum target-versus-realized EIG difference:
{review['max_target_vs_realized_error']:.3g} nats. The realized EIG is used throughout the reported comparisons.
Rule minus the simple schedule has aggregate $z={r['secondary_rule_minus_schedule']['z']:.2f}$;
this is a secondary comparison, not evidence that adapting per instance improves on the schedule.</p>
<p><strong>Scope.</strong> This removes the budget-dependent-class objection for the tested mixture and two budgets.
It does not establish improvement on every problem, every difficulty, all budgets, or over every fixed radius.
The equal-work interpretation remains the explicit reference likelihood-oracle protocol described above;
<code>research/verify_reference_cost.py</code> checks its algebraic equivalence to the cached scores.
The code does not measure those calls in the cached run and does not claim superiority to exact enumeration.
Proposition 13 provides the same-rule consistency argument with declared numerical tolerances.
The frozen experimental solver and the new tolerance-controlled implementation are distinguished explicitly.
This strengthens the restricted solution candidate; it is not a claim of expert verification or general novelty.</p>

'''
p=ROOT/'docs/index.html';s=p.read_text();assert 'id="s5-11"' not in s
needle='<!-- ============================================================ -->\n<h2 id="s-theory">';assert needle in s;s=s.replace(needle,section+needle,1)
s=s.replace('<li><a href="#s5-10">When a radius can help, and a class where it does</a></li>','<li><a href="#s5-10">When a radius can help, and a class where it does</a></li>\n  <li><a href="#s5-11">One fixed class at both budgets</a></li>')
p.write_text(s)
p=ROOT/'research/q01_winners_curse_note.md';s=p.read_text();s+='\n## Exp 20: same fixed class, independent prospective follow-up\n\n'
s+=f'**{r["verdict"]}.** Equal mixture tau={{0.0086,0.0121,0.0172,0.0243}}, unchanged at both budgets; 72,000 instances. Exact realized EIG assessment. Primary weights 1/8, all four z>1.645 required.\n\n'
for name,v in r['primary'].items():s+=f'- Against {name}: mean gain {v["gain"]:+.9f}, SE {v["se"]:.9f}, z={v["z"]:.3f}.\n'
s+='\nPlan clarification and hashes frozen locally before execution, not externally registered. No rerun. See `results/20_fixed_class/confirmation.json`, independent review, provenance manifest, and blog Section 5.11. Cost convention and numerical-solver qualifications above still apply. Human review remains outstanding.\n';p.write_text(s)
p=ROOT/'ai_log/2026-11-29_exp20_and_proof_audit.md';s=p.read_text().replace('Pending completion of the single run; recorded below after it completes.',f'The one run completed: **{r["verdict"]}**. Independent hash and arithmetic review passed. There were {review["clipped_designs"]} clipped designs; maximum truth correction {review["max_target_vs_realized_error"]:.3g} nats. No rerun was performed. The blog records all comparators, per-budget results, individual-cell uncertainty, cost convention and implementation scope.');p.write_text(s)
p=ROOT/'README.md';s=p.read_text();a=s.index('- **(ii) remains unestablished:**');b=s.index('- **Separate side result:**',a)
s=s[:a]+'''- **Restricted evidence on (ii):** Exp 12--15 did not establish the full gain on their first class.
  Exp 19 supports benefit on a constructed local family. Exp 20 tests one fixed mixture
  at two budgets with exact realized-channel EIG assessment; see blog Section 5.11 and
  `results/20_fixed_class/confirmation.json`. Reference-protocol likelihood costs are
  distinguished from cached implementation calls. This is a restricted solution candidate,
  with numerical-tolerance and expert-review qualifications, not a general solution.
- **Same-rule proof:** Proposition 13 covers the tested capped plug-in formula with exact
  evidence. `src/radius_rules.py` supplies the previously missing degenerate-data fallback
  and a tolerance-controlled selector; this is distinct from the frozen experiment kernel.
'''+s[b:];p.write_text(s)
print('Integrated saved result into blog, note, README and AI log; no simulation executed.')
