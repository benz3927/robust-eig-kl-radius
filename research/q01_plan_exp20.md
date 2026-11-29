# Frozen plan for Exp 20: benefit on one FIXED class at two budgets

Written November 29, 2026 by Claude. No pilot was run for this plan. To be committed and pushed BEFORE the run. One run only.

## Why

In Exp 18 and 19 the instance distribution changed with the budget N. A reviewer noted that "class and budget range" should then be stated with care. This run uses one class that does not depend on N.

## Fixed class

- Design types, base EIG, estimator: as in Exp 18 (experiments/local_class_18.py, unchanged).
- Difficulty: the EIG of design k is 0.12 + t_k, t_k independent N(0, tau^2), with tau drawn with equal probability from {0.0086, 0.0121, 0.0172, 0.0243} nats. (These are 0.188 times 1/sqrt(480), 1/sqrt(240), 2/sqrt(480), 2/sqrt(240).)
- The same class is used at N = 240 and at N = 480.

## Rule and comparators

- Rule: the plug-in rule of Exp 17 and 19, unchanged (experiments/19_run.py). It uses only the scores of the instance. It uses no extra likelihood evaluations.
- Comparators: zero radius; fixed 0.01, 0.05, 0.2. All procedures use the same samples: 8 * N * 10 * 9 likelihood evaluations per instance.

## Run

- Seed 20261212 (not used before).
- Eight cells. Scale argument s = tau * sqrt(N) / 0.188:
  - N = 240: s = 0.7071, 1, 1.4142, 2; 10000 instances each.
  - N = 480: s = 1, 1.4142, 2, 2.8284; 8000 instances each.
- Command per cell: `19_run.py 20261212 INST N s`.

## Primary criterion

For each comparator, G = equal-weight mean of the paired mean gain over the eight cells. This is the mean gain over the fixed class, averaged over the two budgets. CONFIRMED only if all four one-sided z > 1.645.

## Reported also

- The same four tests at each budget separately (mean over the four tau values).
- Per-cell gains, and rule minus the schedule 1/(2N).

## Expectations, stated before the run

- Theory says the gain falls as tau * sqrt(N) grows. The cell N = 480, s = 2.83 is new and may show no gain or a small loss.
- A NOT CONFIRMED result will be reported as it is. No second run.

## Pre-execution clarification, Codex, November 29, 2026

No Exp 20 simulation has run when this appendix is written. The decimal tau values
{0.0086, 0.0121, 0.0172, 0.0243} above are the EXACT definition of the fixed
mixture, each with weight 1/4. The approximate scale list is explanatory only:
use s=tau*sqrt(N)/local_class_18.TAU0, whose actual value is 0.18835504111115375.
This removes a rounding discrepancy before observing results.

Implementation: experiments/20_fixed_class_cell.py and 20_fixed_class.py, using
exactly the Exp 19 plug-in formula, KL optimizer, comparators, and sample counts.
Each cell uses an independent SeedSequence([20261212,20,cell_index]) stream.
The sampler's chunks are 250 instances (memory control). Evaluate selected designs
using eig(chan(P,v_of_mu(target_mu))), NOT the unclipped target_mu. Record the
maximum target-versus-realized discrepancy and endpoint clipping count. This is
external assessment only; neither exact truth nor tau enters the radius formula.

The primary criterion, weights and sample counts above are unchanged. Report
per-budget tests, per-cell tests, and the schedule comparison as secondary.
Use sample-variance SEs (ddof=1) and report normal-approximation intervals. A zero
paired variance is reported explicitly, without NaN JSON. Do not pool pilots or
previous confirmations. The one joint alternative is all four aggregate gains
positive; the prespecified intersection-union decision requires all z>1.645.

This is a locally frozen prospective plan, not an externally registered study.
Its SHA256, input/script hashes and exclusive run manifest are saved BEFORE
simulation. No commit or push is performed by Codex. A single execution is
allowed; partial outputs are preserved on failure, with no silent restarts.

Cost convention: the existing reference sampling protocol charges
K*N*N2*(T+1)=8*N*10*9 likelihood evaluations. All comparators reuse identical
traces, and calibration adds zero likelihood queries. The implementation caches
finite channel tables: the reference-protocol charge is NOT an instrumented count
of actual calls. Report both this convention and the finite-table shortcut.
Offline method-development pilots are disclosed separately from per-instance
calibration. No claim is made that this beats exact enumeration of this tiny model.
