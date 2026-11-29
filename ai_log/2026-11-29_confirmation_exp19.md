# AI log: Exp 19 confirmation — November 29, 2026 (Claude)

**Plan.** research/q01_plan_exp19.md, pushed by Ben as commit df70db0 before the run.
**Procedure.** Cloned the repository at df70db0 and ran the four cells of the plan from that clone, once. Seed 20261211 (not used before). Run 21:36 to 21:48 UTC.
**Rule.** The plug-in rule of Exp 17, unchanged. One radius per instance, from the scores only.

## Result: CONFIRMED under the frozen criterion

Equal-weight mean over the four cells (N = 240, 480; difficulty scale 1, 2) of the paired gain of the rule over each comparator:

| Comparator | Mean gain (nats) | z |
|---|---|---|
| zero radius | +0.000139 | +5.5 |
| fixed 0.01 | +0.000591 | +19.6 |
| fixed 0.05 | +0.002759 | +56.8 |
| fixed 0.2 | +0.005708 | +91.2 |

Per cell, gain over zero radius as a share of the zero-radius regret: +3.4% (N 240, scale 1), +4.2% (N 240, scale 2), +3.2% (N 480, scale 1), +0.3% (N 480, scale 2; z = 0.2).

## Secondary, as the plan said

- Rule minus the schedule eps = 1/(2N): +0.0000000 (z = 0.03). At scale 1 the rule was at its cap in 99% of instances and equal to the schedule. At scale 2 it was below the cap in 26% of instances and not different from the schedule (z = -0.5, +0.8).
- So the per-instance estimate adds nothing over the simple schedule on this class.
- Pilot and confirmation disagree on which easier cell is weak (pilot: N = 240; confirmation: N = 480). The gain on the easier class is near the noise level in single cells.

## What this shows

A rule that was fixed before any real-score run on this class beats zero radius and three fixed radii, on average over two difficulty levels and two budgets, at equal cost. The limits of Exp 18 remain: local class, N >= 240, small gain, no human review.
