# Beyond the constructed class: what the new work actually establishes

November 29, 2026. Exploratory Exp 21--23; all runs and tested rules retained.
These do not replace or retroactively strengthen the Exp 20 confirmation criterion.

## Main conclusion

A practically larger robustification effect is present on a published application
model, but neither existing adaptive rule is a broadly reliable radius calibrator.
There are two separate obstacles: transfer across model families, and selecting
radius from the data rather than choosing a favorable fixed radius after testing.

## Exp 21: transfer stress test, negative

Three independent model ensembles: random finite categorical channels, random
continuous periodic densities, and near-tie periodic densities. 24 independent
models/cell, 60 sampling replicates/model, N=120/480, N2=4. Exact evidence and
external EIG assessment. Truth is not supplied to the selector.

Plug-in gain over zero radius (nats; marginal normal 95% model-cluster intervals):

- categorical, N120: -0.000299 [-0.000532,-0.000066].
- categorical, N480: +0.000011 [-0.000011,+0.000033].
- periodic random, N120: -0.000575 [-0.000859,-0.000292].
- periodic random, N480: -0.000020 [-0.000059,+0.000019].
- periodic near ties, N120: -0.000914 [-0.001163,-0.000664].
- periodic near ties, N480: -0.000268 [-0.000350,-0.000187].

Exploratory, unadjusted intervals, only 24 model clusters: not a universal
impossibility claim or a new confirmatory test. The deliberately broad random
families are stress tests, not established applied benchmarks.

## Proposition 14: a valid but low-power scalar-radius guard

Uniform validation comparison bounds permit selecting between radius zero and
the plug-in radius using the same full-budget traces, while P(worse than the
full-budget zero choice)<=delta under bounded independent unbiased outer scores.
The returned choice is a robust maximizer at the returned radius. A generic
arbitrary proposal need not have that representation, but this one does.

Known likelihood bounds are required. No switches were certified in ANY Exp 21
cell: it defaulted to zero. Thus the safeguard gives a controlled fallback, not
an empirical benefit. It must not be advertised as having solved useful calibration.
The preliminary plan was too cautious about the scalar-radius representation;
the post-run mathematical clarification is recorded without altering the frozen plan.

## Exp 22: published pharmacokinetic application, useful effect

Source: Go & Isaac, 2022, Appendix A.4, equations 32--33:
https://proceedings.mlr.press/v180/go22a/go22a.pdf

Three continuous lognormal pharmacokinetic parameters, nonlinear concentration,
heteroskedastic Gaussian observations, 12 blood-sampling times. Plain NMC evidence,
not trained VNMC/ACE and not a numerical reproduction of the paper's figure.
300 paired replicates at each budget; actual log-likelihood array evaluations
counted: 126,720 or 990,720 per replicate, identically for all compared rules.
Exact EIG is unavailable to the selector; external Gaussian-Hermite assessment
uses prior orders 9 and 13 with 40 conditional-outcome nodes.

- N80,M32: plug-in gain vs zero +0.022440 [0.014517,0.030363] nats,
  about 26.9% reduction in zero-radius selection regret.
- N160,M128: +0.007342 [0.004133,0.010550], about 25.1% reduction.
- Plugin and schedule selected identically on all 600 replicates.
- Fixed radius .05 had larger observed gains: +0.040840 and +0.010801.

This answers one dissatisfaction: a meaningful-sized benefit need not be limited
to the equalized toy class. It does NOT show the adaptive calibration is best.
The 9/13-node reference EIGs differ by at most 0.000568 nats. The best design is
16 hours at both orders. Aggregate gain sensitivity to reference order is much
smaller than the gains (saved per rule). This is a convergence diagnostic, NOT
a rigorous quadrature error bound. Intervals cover sampling noise, not numerical
reference error. There is only one prior/model instance, so this does not establish
transfer across an application family.

## Exp 23: earlier discrepancy calibration on the same application, mixed/negative

Fresh 300 replicates per budget after seeing Exp 22; clearly exploratory. The
pre-existing capped discrepancy formula is unchanged, with no fitted multipliers.
PCE lower and NMC upper traces reuse the likelihood arrays; zero additional calls.

- N80,M32: discrepancy gain +0.019775 [0.013050,0.026500] over zero.
- N160,M128: +0.002152 [-0.000452,0.004757], inconclusive.
- Mean discrepancy radii: .004140 and .000315.
- It loses to the schedule, plug-in and every fixed comparator in BOTH budgets
  under the reported marginal paired intervals. Full pairwise results are saved.
- NMC upper bias is visibly design dependent; mean upper/lower discrepancy is
  an estimation-error proxy, not automatically a design-ranking correction.

## Proof and cost boundaries

Proposition 14 does NOT apply to this PK experiment: NMC scores are biased and
unbounded. Proposition 13's exact-evidence assumptions likewise cannot simply
be transferred. Do not silently clip or apply a nominal confidence certificate.
The application experiment counts likelihood density evaluations directly.
Quadrature is external assessment, not a calibration/tuning input. All candidates
use common NMC traces, and compute-only postprocessing does not add model queries.
The external references and all source/output hashes are retained.

## Next research question, not a completed solution

How can complementary estimator samples identify DESIGN-DEPENDENT ranking bias,
with an equal-budget advantage over spending that work on a better zero-radius
estimate? The present evidence suggests that merely estimating an average error
scale or penalizing spread does not answer that question.

Before another favorable claim, a new method would need independent tests across
multiple applied instances, same-budget reallocated zero-radius controls, and
explicit evidence-bias/tail control. No claim is made that these are already done.
The successful restricted Exp 20 answer remains intact; broad usefulness is a
separate, still-open objective in this project.
