# AI session - 2026-11-29 (late morning) - Ben (with Claude; Codex advised on the design)

**Goal:** one tightly scoped, prospective test of Q01 part (ii): does the adaptive rule beat
zero and the prespecified fixed radii on average over a range of budgets?

**Plan:** `research/q01_prospective_plan_1129.md`, saved to the repo before running (file time
only; not git-committed first). Frozen: the rule, comparators (eps = 0, 0.01, 0.05, 0.2),
3 models x 3 budgets, replicate counts, seed, equal-weight average, Bonferroni over 4
comparators, pass/partial/fail criterion. Codex's advice adopted: call it a prospective
follow-up (earlier exploration is not erased), fix weights in advance, report each budget.

**Result (Exp 14, one run, nothing changed afterwards):** mean gain of the rule, nats,
with adjusted 95% intervals
- vs zero radius:  +0.000036  [+0.000011, +0.000061]
- vs fixed 0.01:   +0.000020  [-0.000001, +0.000041]
- vs fixed 0.05:   +0.000095  [+0.000056, +0.000134]
- vs fixed 0.2:    +0.000668  [+0.000607, +0.000729]
**Verdict under the frozen criterion: PARTIAL.** The rule beat zero, 0.05 and 0.2 on average,
but the interval against fixed 0.01 includes zero (by a hair). We do not round this up.

**Reading it honestly:**
- The gains are very small. In pick rate the rule ranged from 0.5 points worse to 0.7 points
  better than zero across the nine cells (designs differ by 0.009-0.036 nats).
- The pattern matches the idea being tested: fixed 0.05 does well at the small budget and
  badly at the large one, fixed 0.01 the reverse in places; the adaptive radius shrinks with
  the budget (0.016 -> 0.004 -> 0.001) and is never the worst.
- At multiplier 1.04 the rule was slightly worse than zero at all three budgets.
- One pilot-derived channel family, normal-approximation intervals, AI-run and not yet
  reviewed by a person. Part (ii) of Q01 is still not established.

## Codex review, after results

Recomputed all four aggregates from the nine saved cell summaries; their values,
weights, variance aggregation and primary PARTIAL verdict match. Confirmed actual
N2=10 and budgets 7200/28800/115200, and found that the frozen plan text instead
says N2=5. Preserved that text and appended a dated discrepancy annotation.
Added duplicate-cell, expected-replication and budget guards without changing
any outcome, weight, comparator, seed or primary inference criterion.

A separate one-sided intersection–union analysis was identified after results:
for the conjunctive directional hypothesis all four G_c>0, max(one-sided p_c)
is a valid global p-value if the component p-values are valid. Its normal-
approximation value here is .007448. This is labeled secondary/exploratory;
it does not retcon the primary criterion or turn PARTIAL into PASS. The proof
and reproducible audit are in research/review_exp14.md and .py. No nine-cell
simulation rerun, extra tuning, commit or push was performed in this review.
