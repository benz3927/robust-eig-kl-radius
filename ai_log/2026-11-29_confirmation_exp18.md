# AI log: Exp 18 confirmation — November 29, 2026 (Claude)

**Plan.** research/q01_plan_exp18.md, pushed by Ben as commit db57ef7 before the run.
**Procedure.** Cloned the repository at db57ef7 and ran the two commands of the plan from that clone, once. Seed 20261210 (not used before). Run 18:52 to 19:00 UTC. No other assistant ran it.
**Hashes of the code used.** 18_run.py 728edbd1…, local_class_18.py 0a96f144…, src/q01_selection.py 08163b4d… (same as in Exp 15).

## Result: CONFIRMED under the frozen criterion

Mean paired gain of the rule (eps = 1/(2N)) over each comparator, equal weight on N = 240 and N = 480:

| Comparator | Mean gain (nats) | z |
|---|---|---|
| zero radius | +0.000222 | +9.1 |
| fixed 0.01 | +0.000412 | +14.8 |
| fixed 0.05 | +0.001921 | +46.8 |
| fixed 0.2 | +0.004055 | +81.1 |

Per budget, gain over zero radius: +4.6% of the zero-radius regret at N = 240 (z = 7.3), +4.1% at N = 480 (z = 5.4). All fixed radii were worse than zero at both budgets.

## What this does and does not show

- It shows: on this constructed class and these two budgets, the schedule eps_N = 1/(2N) selects designs with higher nominal EIG than zero radius and than the three fixed radii, at equal cost.
- The gain is small: about 4% of the regret, 0.0002 nats.
- lam0 = 1.0 and the budget range came from pilots on the same class. The class is local (EIG gaps scale with N^(-1/2)). The rule is a schedule with a class-tuned constant, not a per-instance data-driven radius.
- N < 240 is excluded; in a pilot the rule lost at N = 60.
- Theorem 11 is a proof sketch and has not been reviewed.
- Q01 is not solved in general. This is a partial, positive answer to its benefit condition on one class and range.
