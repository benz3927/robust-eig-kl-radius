# Exp 20 and an audit of the proposed solution

Date: November 29, 2026. Assistant: Codex. User instruction: work on experiments
and proofs. This authorizes the work; no teammate review or contribution is invented.

## Generate and freeze

Read Q01's full supplied formulation, the uncommitted Exp 20 plan, Prop 13,
Exp 19 code and local-class generator. Before any Exp 20 samples:
- Resolved the discrepancy between exact decimal tau values and approximate scale arguments.
- Defined the fixed mixture by exact tau values, unchanged across budgets.
- Specified independent cell seed streams, exact realized-channel EIG assessment,
  chunk size, sample-variance SEs and no-NaN output behavior.
- Retained sample sizes, all comparators, equal weights and the all-z>1.645 decision.
- Froze file hashes and created an exclusive manifest. No external registration,
  commit or push was made; this is a locally frozen prospective follow-up.

Ran `experiments/20_fixed_class.py` once, with four cell workers. No seed search,
rerun or successful-subset analysis. Per-cell outputs and stderr are preserved.

## Check and refine the proof

Independently derived Proposition 13. The bound can improve from 2h+2p to 2h+p;
add numerical-score error and optimization tolerance explicitly. The exact-evidence
estimator is unbiased for realized channel EIG. Outer independence is at N, not N*N2.
A global log-ratio range log(1576) replaces the smaller unsupported global bound.
Fixed solver iterations do not themselves establish asymptotically vanishing error.

Added primal/dual score certificates and a total plug-in rule. Equal empirical
spreads have a 0/0 corner case in the historical formula; the total version uses
radius zero there and otherwise agrees with it. Its default score tolerance N^-2
provides the vanishing-error condition for the consistency theorem. This is a
separate completed implementation, not a silent change to the frozen experiment.

48 independent numerical solver checks passed with maximum primal/dual gap
9.05e-15. Another 80 interval comparisons passed at width 1e-10. Formula agreement,
degenerate fallback, radius cap and certified selection were also checked.
These are numerical checks, not formal floating-point verification.

Theorem 11 needed more than rare-clipping reassurance: specify a feasible truncated
normal construction, an exact smooth inverse, and a unique base population winner
for each fixed-radius comparator. Without the latter the claimed zero limit can
fail. Fixed-grid interpolation also cannot simply be ignored as N tends to infinity.
The corrected argument is separate from the finite-budget confirmation.

## Cost and evaluation corrections

Existing scripts assess target EIG, though interpolation/clipping can change it.
Exp 20 assesses realized-channel EIG. No truth enters radius choice.

The reference cost 8*N*10*9 is not an instrumented count in cached-table code.
An explicit deterministic oracle audit made exactly 2160 calls and reproduced
cached scores with zero numerical difference. Thus the declared sampling protocol
can generate these scores at the stated budget; actual cached computation costs
less. Both distinctions are documented. Offline research pilots are not automatically
per-instance calibration. This does not claim superiority over exact enumeration.

## Outcome

The one run completed: **CONFIRMED**. Independent hash and arithmetic review passed. There were 1 clipped designs; maximum truth correction 0.00956 nats. No rerun was performed. The blog records all comparators, per-budget results, individual-cell uncertainty, cost convention and implementation scope.

Further proof clarification: supplied an explicit actual-EIG realization for Prop 12 and a shared tie convention; removed the unsupported statistical-indistinguishability inference. No numerical experiment was needed for that exact construction.
