# Exploring broader usefulness after the restricted answer

User asked for help with the lack of a broadly useful calibration method.
Assistant: Codex, November 29, 2026. No collaborator roles or human review invented.

1. Derived a simultaneous-pair validation guard. Reusing validation data in both
   candidate selection and testing is justified by a uniform bound over every
   ordered pair; a naive one-pair test would not suffice. It controls probability
   of degradation, not positive expected gain. A later check corrected an overly
   cautious preliminary statement: when the proposal is a robust argmax, choosing
   between it and zero DOES return a scalar radius with its robust maximizer.
2. Froze the exploratory Exp 21 plan and source hashes; ran all three transfer
   ensembles at both budgets, retaining every result. Existing plug-in calibration
   often hurt. The conservative guard made zero switches. Did not declare a pass.
3. Read the official Go--Isaac paper, Appendix A.4, and implemented its nonlinear
   pharmacokinetic model with continuous parameters and outcomes. Integrated its
   independent Gaussian observation noises analytically. Checked concentration
   against the source equation and its equal-rate limit.
4. Froze and ran Exp 22: unchanged rule, plain NMC (not trained VNMC/ACE), explicit
   equal likelihood counts, independent quadrature assessment. Positive effect
   over zero; fixed .05 better; plug-in identical to simple schedule. Quadrature
   convergence and aggregate gain sensitivity reported, not treated as rigorous
   error bounds. The bounded-unbiased guard was NOT applied to biased unbounded NMC.
5. After seeing Exp 22, froze the explicitly exploratory Exp 23 plan to test the
   PRE-EXISTING discrepancy rule without changing multipliers. Fresh seed, upper
   and lower traces from the same likelihood arrays, no extra evaluations. It
   helped over zero at the smaller budget but lost to all tested alternatives.
6. Independently reconstructed saved summaries from raw replicate choices and
   model-cluster summaries; checked all source/output hashes and likelihood counts.
   All checks passed; no simulations were rerun and no failures were hidden.

Outcome: robustification can have a meaningful-sized effect on an application,
while current radius calibration remains weak. New proof is conditional; no claim
of general calibration, verified novelty or a completed application-family result.
See `research/q01_broader_use_findings.md` for exact findings and limitations.
