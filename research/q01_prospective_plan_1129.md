# Prospective follow-up plan for Q01 part (ii) - written 2026-11-29, before running

Status: a prospective plan written after exploratory work (Exp 12, Exp 13 and 36 pilots).
Writing it down now does not erase that earlier exploration. The plan file was saved to the
repo before the experiment ran, but it was not git-committed first, so the only evidence of
ordering is the file time and this statement.

## Frozen choices
- **Adaptive rule:** `capped_discrepancy_radius` in `src/q01_selection.py`, unchanged.
  Design = argmax of `robust_mean_batch(NMC trace, eps_hat)`.
- **Comparators (prespecified fixed radii):** eps = 0, 0.01, 0.05, 0.2 on the same NMC traces.
- **Model family:** the Exp 12 six-state, four-outcome channel pair with second-channel
  multipliers 0.96, 1.00, 1.04. (1.04 is included although the rule did not help there in Exp 13.)
- **Budgets (N, M), N2 = 5:** (60, 5), (120, 11), (240, 23), i.e. 7,200 / 28,800 / 115,200
  likelihood evaluations per procedure. All methods use the same traces, so cost is equal.
  The rule makes no extra likelihood calls. No tuning or validation runs.
- **Replicates:** 20,000 at (60, 5); 10,000 at each larger budget. Seed base 20261130,
  not used before.
- **Assessment:** exact channel EIG of the chosen design, computed after all choices.

## Primary outcome and criterion
For each comparator c, G_c = equal-weight mean over the 9 cells (3 models x 3 budgets) of the
paired gain in nominal EIG, rule minus c. Intervals: normal approximation, Bonferroni over the
4 comparators (z = 2.498), cells independent.
- **Pass:** adjusted lower bound of G_c > 0 for all four comparators.
- **Partial:** lower bound > 0 against zero radius only.
- **Fail:** otherwise.
All 36 cell-level gains are reported whatever the outcome. One run only; no reruns with
changed settings.

## What a pass would and would not mean
A pass would be evidence for part (ii) on this one small, pilot-derived channel family
and these estimators. It would not solve Q01 in general. A fail is kept and reported.

## Review note added after the results, November 29

The frozen text above is internally inconsistent: it says N2=5, but its listed
budgets correspond to N2=10. The implementation loads N2=10 from the original
confirmation JSON; every saved cell matches that setting. Equal-work comparisons
therefore hold, but the plan was not fully unambiguous. We preserve this discrepancy
rather than silently changing the original frozen choices. The primary weights,
comparators, inference criterion and PARTIAL verdict are unchanged. There is no
externally authenticated preregistration of this file's ordering.
