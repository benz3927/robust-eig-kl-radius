# Frozen plan for Exp 19: a per-instance data-driven radius on real simulated EIG scores

Written November 29, 2026 by Claude after one pilot (results/19_pilot.txt). To be committed and pushed BEFORE the run. One run only.

## Rule under test

The plug-in rule of Exp 17, unchanged (it was pushed in commit 4d01ed7, before any real-score run on this class):

- tau2_hat = max(variance of the K scores - mean of sd_hat_k^2 / N, 1e-12)
- lam_hat = min(1, (J_K / a_K) * R_hat / sqrt(tau2_hat * N))
- eps_hat = lam_hat^2 / (2N), one radius per instance, from the scores only.

## Claim

On the class of Exp 18 with difficulty scales 1 and 2 (tau0 multiplied by 1 or 2) and budgets N = 240 and 480, the rule gives higher mean nominal EIG of the selected design than zero radius and than each fixed radius 0.01, 0.05, 0.2, at equal likelihood evaluations.

## Run

- Script experiments/19_run.py, class code experiments/local_class_18.py, both unchanged.
- Seed 20261211 (pilot used 20261206; Exp 18 used 20261204, 20261205, 20261210).
- Four cells: (N, scale) = (240, 1), (240, 2), (480, 1), (480, 2). Instances 10000 at N = 240 and 8000 at N = 480.

## Primary criterion

For each comparator, G = equal-weight mean of the paired mean gain over the four cells; SE from the four independent cells. CONFIRMED only if all four one-sided z > 1.645.

## Reported also, not part of the criterion

- Per-cell gains.
- Rule minus the schedule eps = 1/(2N).

## Known from the pilot, stated before the run

- At scale 1 the rule is at its cap lam_hat = 1 in 99% of instances. There it is the same as the Exp 18 schedule. So this run mostly tests the cap, not the adaptation.
- At scale 2 the rule is below the cap in about 25% of instances. In the pilot it was not better than the schedule (z = -1.7 and -0.6), and its gain over zero was 0.0% at N = 240.
- So a CONFIRMED result would show that a rule fixed before the real-score work beats zero and fixed radii on a wider class. It would not show that estimating the radius per instance adds anything over the simple schedule.
- The class is still local, and N < 240 is excluded.
