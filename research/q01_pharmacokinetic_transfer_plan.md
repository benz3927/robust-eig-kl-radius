# Exploratory application transfer: Go--Isaac pharmacokinetic model

November 29, 2026. Follow-up after the negative Exp 21 transfer stress test.
This is exploratory, not an untouched confirmation, and all results will be reported.

Source: https://proceedings.mlr.press/v180/go22a/go22a.pdf Appendix A.4,
equations 32--33. log(ka,ke,V) mean [0.1,log(0.1),log(20)], covariance .05 I,
condition ka>ke. Concentration c(t)=400/V * ka/(ka-ke)*(exp(-ke*t)-exp(-ka*t));
y|theta,t is normal with mean c and variance .01*c^2+.1, integrating the two
independent noise terms in the source. Use stable expm1 form near equal rates.

Fixed designs: t={.25,.5,1,2,3,4,6,8,10,12,16,24}. No search or tuning of designs.
Plain NMC evidence estimator (not the paper's trained VNMC/ACE networks).
Budgets: (N,M,N2)=(80,32,4),(160,128,4), 300 replicates each. Same traces for zero,
schedule, plug-in and fixed .01,.05,.2. Exact likelihood query counts
K*N*N2*(M+1) per replicate, including own log density and M evidence terms.
Sample independent inner prior draws per replicate/design, shared across its outcomes.
No proposal training or validation. Prior draws are rejection sampled for ka>ke.
SeedSequence([20261214,22,budget_index,replicate_block]), blocks of ten replicates.
Freeze hashes and exclusive manifest before execution, one exploratory run.

External reference: deterministic Gaussian-Hermite integration of the 3D log prior
and 1D outcome. Compare 9 and 13 prior nodes per dimension, 40 outcome nodes.
Report convergence discrepancy and sensitivity of aggregate gain to references;
do NOT call that a rigorous error bound. Unresolved ranking uncertainty remains
unresolved. Higher-accuracy reference is never supplied to the selector or radius.

No Proposition 14 guard: log-ratio scores are unbounded and NMC is biased; its
bounded-unbiased-score guarantee DOES NOT cover this benchmark. Do not force it
through by clipping scores or asserting an unproved bound. Consistency likewise
requires an appropriate evidence-error argument beyond Proposition 13.
