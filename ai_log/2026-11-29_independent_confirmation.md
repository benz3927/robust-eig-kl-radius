# Independent confirmation, experiment 15 — November 29, 2026

**Authorization:** the user supplied the output showing the frozen Exp 15 plan
committed and pushed as 68e67a3. No existing Exp 15 results were found.

## Procedure

Checked the local frozen inputs byte-for-byte against that commit. Generated the
Exp 15 runner from committed Exp 14, changing seed, output names and analysis as
the plan specified. Added operational guards and an exclusive run manifest to
prevent accidental repetitions. The run_model AST is identical to frozen Exp 14.
Used seed 20261201, N2=10, all three fixed models and three budgets, and the
specified 20,000/10,000/10,000 replicates. Total 120,000 independent simulation
replicates across nine cells. Both estimators reused likelihood values; all
procedures had budgets 7200, 28800 or 115200 as specified. No tuning or extra
validation model evaluations were added.

Ran ONCE. Started 16:11:20 UTC, completed 16:13:31 UTC, Nov 29. Frozen inputs and
runner hashes, timestamps, and result hashes are in results/15_run_manifest.json.
No numerical method or criterion was changed in response to intermediate output.

## Primary result

**NOT CONFIRMED** under the frozen all-four-z>1.645 criterion.
- eps=0:    gain .0000525767, z=5.28657, p=6.23e-8.
- eps=.01:  gain .00000767497, z=.911978, p=.180890.
- eps=.05:  gain .0000947028, z=6.03944, p=7.73e-10.
- eps=.2:   gain .000662883, z=27.2625, p=5.90e-164.
The joint one-sided p is the maximum, .180890. Bonferroni two-sided intervals
are also reported as preplanned, and all 36 cell-level gains are retained.

The adaptive method has tiny supported average gains over three comparators,
but its advantage over fixed .01 is inconclusive. This does not show the methods
are equal or rule out other algorithms. It does not establish the full planned
restricted claim, and Q01 remains unresolved.

## Verification and stopping

The independent saved-data audit checks nine unique cells, all budgets and
replication counts, pick-rate/EIG gain identities, equal-weight mean and variance
aggregation, every component z/p and reported interval, frozen hashes, identical
sampling kernel, and no seed reuse with Exp 13 or 14. See research/verify_exp15.py
and results/15_verification.json. The audit does not generate simulation data.
No additional confirmation or outcome-dependent repeat was run. The plan is kept
unchanged. Ordinary presentation/figure rendering does not rerun the experiment.

All new outputs and documentation are local. No commit, push, team message or
course submission was performed by Codex in this confirmation session.
