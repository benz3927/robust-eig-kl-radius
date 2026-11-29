# Frozen plan for Exp 18: benefit on a local class, real simulated EIG scores

Written November 29, 2026 by Claude, after two pilot runs (results/18_pilot.txt). To be committed and pushed BEFORE the run. One run only.

## Claim under test

On the class below and the budgets N = 240 and N = 480, the radius schedule eps_N = lam0^2 / (2N) with lam0 = 1.0 gives higher mean nominal EIG of the selected design than zero radius and than each fixed radius 0.01, 0.05, 0.2, at equal likelihood evaluations.

## What was chosen from the pilots (so it is not tested by them)

- lam0 = 1.0. The pilots tried 0.5, 1.0, 1.53.
- The budgets 240 and 480. In pilot 1 the rule was worse than zero at N = 60 and tied at N = 120. Those budgets are outside the claim.

## Class (code: experiments/local_class_18.py, unchanged)

- 8 design types. 8 prior states (uniform), 4 outcomes. Each type is a mixture v * P_k + (1 - v) * uniform.
- Base EIG mu0 = 0.12 for every type. Types differ in score spread (0.14 to 0.29).
- Instance: design k has EIG mu0 + t_k, with t_k independent N(0, tau0^2 / N), tau0 = 0.188. So the class is local: EIG differences are of the size of the estimation noise at budget N.
- Score: N prior draws, N2 = 10 outcomes each, evidence by enumeration of the 8 states. Cost per design N * 10 * 9 likelihood evaluations, the same for every rule.
- Robust score: robust_mean_batch from src/q01_selection.py (unchanged).

## Run

- Script experiments/18_run.py. Seed 20261210 (pilots used 20261204 and 20261205).
- Instances: 20000 at N = 240, 14000 at N = 480 (compute limit).
- Commands: `18_run.py 20261210 20000 240 1.0 0.01,0.05,0.2` and `18_run.py 20261210 14000 480 1.0 0.01,0.05,0.2`.

## Primary criterion

For each of the four comparators c: G_c = equal-weight mean over the two budgets of the paired mean gain (rule minus c). SE from the two independent budget runs. CONFIRMED only if all four one-sided z > 1.645. Otherwise NOT CONFIRMED. Per-budget gains are reported also.

## Limits, stated before the run

- lam0 is a constant tuned on this class by pilots. It is not estimated from the data of each instance.
- The class changes with N (local alternatives). A result here does not show a gain on a fixed class at all budgets.
- The claim excludes N < 240.
- A CONFIRMED result supports Q01's benefit condition on this class and range only. It is not a general solution.
