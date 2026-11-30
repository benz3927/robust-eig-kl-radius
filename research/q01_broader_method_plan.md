# Broader-use follow-up: validation guard and transfer stress test

November 29, 2026. Exploratory method development, NOT another confirmation.
Previous Exp 18--20 results and frozen kernels are unchanged.

Question: can a rule diagnose from nominal samples when it has evidence to replace
the full-budget zero-radius design, rather than always applying a spread penalty?

Method: form the full-budget zero-radius design and the full-budget plug-in robust
design. Use a fixed validation slice of those SAME evaluated traces. A uniform
all-design mean bound makes reuse legitimate even though both candidates depend
on that slice. Switch only if the validation lower bound on their EIG difference
is positive; otherwise keep the full-budget zero-radius choice. No extra likelihood
queries. All designs were already evaluated. This is a fallback rule; it is not
necessarily the argmax of REIG at one scalar radius. Report that distinction.

Proof scope: independent unbiased bounded outer scores, finite K; exact evidence.
A finite-sample non-degradation probability guarantee is possible. Strict average
improvement is NOT implied and may be absent because the guard has little power.
The guarantee may use known model bounds; these are available in the test models.

Stress test: independently generated random categorical channels and continuous
periodic likelihoods, plus a near-tie continuous family. No exact EIG enters any
radius, gate or choice. Exact/numerical truth is external assessment only.
K=8,N2=4,N in {120,480}, 24 independent model instances per family/budget,
60 sampling replicates per instance. Compare full-budget zero, schedule 1/(2N),
plug-in, validation-guarded plug-in, and fixed .01,.05,.2. Fixed seeds from
SeedSequence([20261213,21,family_index,budget_index,model_index]). Report every
family and budget, selection regret, switch rates, and paired gains. Uncertainty
uses model-instance clusters, not all replicates as independent model draws.

This is a transfer exploration, not evidence of a generally useful method by
construction. No tuning against the evaluation truth; no seed replacement or
selection of successful families. Store plan/source hashes before execution.
