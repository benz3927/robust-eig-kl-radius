# Independent confirmation plan (Exp 15) - written 2026-11-29, to be git-committed BEFORE running

## Why this exists
Exp 14 gave a PARTIAL result under its own criterion. Afterwards, a one-sided joint test was
identified that would have supported the claim (p about 0.0075). Because that test was chosen
after seeing Exp 14, it proves nothing there. This plan applies it, unchanged, to new data.
This is the only confirmation run. Whatever it shows is reported and no further runs follow.

## The claim being tested
On the model class and budgets below, the capped-discrepancy rule has higher nominal EIG,
on equal-weight average, than each of the prespecified fixed radii 0, 0.01, 0.05 and 0.2,
at the same number of likelihood evaluations.

## Frozen choices (identical to what Exp 14 actually ran)
- Rule: `capped_discrepancy_radius` in `src/q01_selection.py`, unchanged; design = argmax of
  `robust_mean_batch(NMC trace, eps_hat)`; cap N^(-1/2).
- Comparators: fixed eps = 0, 0.01, 0.05, 0.2 on the same NMC traces.
- Models: Exp 12 channel pair, second-channel multipliers 0.96, 1.00, 1.04.
- Sampler: N outer draws, **N2 = 10** outcomes each (Exp 14's plan text wrongly said 5; the
  code used 10), one shared set of M inner prior draws per design.
- Budgets (N, M): (60, 5), (120, 11), (240, 23) = 7,200 / 28,800 / 115,200 likelihood
  evaluations per procedure. All methods share traces, so cost is equal. The rule adds no
  likelihood calls. No tuning or validation runs.
- Replicates: 20,000 / 10,000 / 10,000. Seed base **20261201** (never used).
- Code: `experiments/14_prospective_budget_range.py` with only the seed, output file names and
  the analysis below changed. Assessment by exact channel EIG after all choices.

## Analysis (chosen now, before the data exist)
For each comparator c: G_c = equal-weight mean over the 9 cells of the paired gain, rule minus c;
SE from independent cells; z_c = G_c / SE_c.
- **Confirmed:** all four one-sided tests reject at the 5% level, i.e. min_c z_c > 1.645
  (intersection-union test; no multiplicity adjustment is needed for an "all of" claim).
- **Not confirmed:** otherwise.
Also reported, without affecting the verdict: all 36 cell-level gains, pick rates, median
radii, and the Exp 14-style Bonferroni intervals.

## What a confirmation would and would not mean
It would support part (ii) of Q01 on this one small, pilot-derived channel class, for these
estimators and this budget range, with very small effect sizes. Together with Prop 8 (same
sampler and rule) it would be a restricted answer to both parts. It would not be a general
solution, has not been reviewed by an expert, and novelty is unchecked.
