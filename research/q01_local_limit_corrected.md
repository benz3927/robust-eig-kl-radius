# Corrected local-limit result: a precise version of Theorem 11

November 29, 2026. Mathematical argument by AI; expert review remains outstanding.
This replaces the unconditional fixed-radius claim in the earlier sketch.

## Construction and assumptions

There are fixed K>=3 finite-state, finite-outcome channel types. Each has a smooth
one-parameter family near an interior base channel. At the base each has EIG mu0;
its EIG derivative with respect to its channel parameter is nonzero. All entries
are bounded away from zero. Thus the inverse-function theorem supplies an EXACT
local inverse from EIG to channel parameter. The theory uses that inverse, not a
fixed-resolution interpolation grid.

At sample size N, independently draw xi_k~N(0,1), and set target EIG
mu0+tau0*xi_k/sqrt(N). Outside a fixed feasible neighborhood of mu0, truncate the
target to that neighborhood before inversion. The truncation probability tends
to zero exponentially. It also ensures a realizable channel on every draw.

For each design obtain N independent outer scores, averaging N2 fixed independent
conditional outcomes using EXACT evidence. Outer scores are bounded, unbiased for
that design's realized EIG, and have variance converging to sigma_k^2>0.
The sampling noise is independent across designs, conditional on xi. The limiting
sigma_k are not all equal. Fix lambda>0 and use eps_N=lambda^2/(2N).
Require numerical score error o(N^(-1/2)) for this local-value limit.

## Limit argument

Conditionally on each fixed xi, bounded triangular-array CLTs give
sqrt(N)*(sample_mean_k-mu0) -> tau0*xi_k + sigma_k*Z_k,
with independent standard normal Z_k independent of xi.
The sample SD converges to sigma_k. For bounded scores with variance bounded away
from zero, the empirical KL minimum has the small-radius expansion

r_k = sample_mean_k - sample_SD_k*sqrt(2 eps_N) + O_p(eps_N).

One obtains this by expanding the empirical log moment generating function at
tilting parameter zero; boundedness controls the remainder uniformly on a fixed
neighborhood, and positive limiting variance keeps the minimizing tilt there.
Consequently sqrt(N)*(r_k-mu0) converges jointly to

tau0*xi_k + sigma_k*Z_k - lambda*sigma_k.

The maximizer has almost surely no ties. The continuous mapping theorem gives
convergence of selected indices jointly with xi. The scaled realized EIG of any
selected design is dominated by tau0*max_k|xi_k|, an integrable random variable
(the truncation does not increase that bound). Hence uniform integrability gives

sqrt(N)*E[mu_selected-mu0] -> V_G(lambda),

where V_G(lambda)=E[tau0*xi_argmax(tau0*xi+sigma*Z-lambda*sigma)].
The pair-boundary calculation in Proposition 9 has V_G'(0)>0 for K>=3 and
nonconstant positive spreads. Therefore sufficiently small positive lambda has
strictly greater limiting value than zero radius. This is an existence result;
it does NOT certify lambda=1 at the tested finite sample sizes.

## Fixed positive radii: missing assumption repaired

For EACH prespecified comparator radius e>0 require the base-channel population
robust OUTER-SCORE functionals to have a UNIQUE maximizing type with positive gap.
The functional concerns the N2-noisy score distribution actually robustified,
not just the conditional-information means. Variances alone do not determine it.
Uniform laws of large numbers and continuity of the finite-support robust
functional then imply selection of that fixed type with probability tending to
one. Since each xi_k has mean zero and the same integrable domination applies,
its scaled selected EIG tends to zero. This is below V_G(0)>0 and, for a small
positive lambda, below V_G(lambda).

Without uniqueness, a fixed-radius comparator can still select among tied types
using local EIG fluctuations. Its limit need NOT be zero. The old unconditional
sentence was unsupported and must not be used.

## Relation to the experiment and consistency

The local result describes a budget-dependent ensemble; it does not itself prove
benefit on a fixed ensemble. Exp 20 addresses the latter empirically. Exp 20 is
not needed to make the conditional local limit meaningful.

The code's fixed-resolution v_of_mu interpolation approximates the inverse; its
finite error does not automatically vanish at the rate needed as N->infinity.
Do not claim that this exact local-limit theorem is literally an asymptotic theorem
for an indefinitely fixed interpolation grid. Finite-budget assessment uses the
realized channel EIG to avoid that issue. Fixed-instance nominal consistency of
the exact-evidence rule follows separately from Proposition 13, and only requires
vanishing numerical tolerances rather than this local-limit rate.
