# Review of Exp 14 — November 29, 2026

## Primary result stays PARTIAL

Recalculation from the nine saved cell summaries reproduces all four aggregate
means, standard errors and Bonferroni two-sided confidence intervals. Each cell
has weight 1/9 despite different replication counts. Independent-cell variance
aggregation is sqrt(sum(SE_cell²))/9. Distinct cell seed ranges support the
intended independent-trial design. Equal likelihood cost is maintained.

The interval against fixed 0.01 crosses zero. The frozen decision criterion was
not met. Do not round that crossing away or relabel the primary result as PASS.
This audit did not rerun all nine simulation cells.

## Plan discrepancy

The original plan says N2=5, while its listed budgets are 7200/28800/115200 and
the implementation loads N2=10. The listed budgets match 10, not 5. The plan now
has a dated review annotation preserving the original text. This discrepancy
weakens the claim of a perfectly unambiguous frozen procedure. There is no
independently authenticated preregistration or before-results code hash.

## Secondary statistical distinction, identified after results

A simultaneous two-sided confidence statement is stronger than a single
conjunctive directional claim. For the latter, define G_c as each of the four
fixed-weight mean nominal EIG gains. The hypotheses are

H0: at least one G_c <= 0; H1: every G_c > 0.

If p_c is a valid one-sided p-value for G_c <= 0, then p_joint = max_c p_c is a
valid intersection–union p-value for H0. Proof: under H0 choose a true component
null c0. For any alpha,

P(p_joint <= alpha) <= P(p_c0 <= alpha) <= alpha.

No independence between comparators is needed for this inequality. The normal
approximation is still an assumption for the component p-values calculated here.
This is a standard construction, not a new theorem. See Berger & Hsu (1996),
*Bioequivalence trials, intersection-union tests and equivalence confidence sets*,
[Statistical Science](https://doi.org/10.1214/ss/1032280304).

Using the existing summaries gives one-sided normal p-values approximately
0.000150, 0.007448, 4.50e-10, and 1.35e-165. Their maximum is **0.007448**.
Thus this secondary test provides exploratory support for the joint directional
claim on the stipulated nine-cell average. It does not supply simultaneous
95% two-sided intervals, a per-model/per-budget improvement, or a general Q01
solution. It was identified after the results and must be labeled as such.
The prospective Bonferroni criterion and PARTIAL verdict are unchanged.

## Reproducibility

Run `python research/review_exp14.py`. It verifies budgets, unique cells,
pick-rate/EIG gain identities and aggregate arithmetic, then writes source hashes
and the clearly labeled secondary analysis to `results/14_verification.json`.
No additional model evaluations are performed by this review.
