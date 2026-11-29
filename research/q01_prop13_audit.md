# Proposition 13: independent derivation and implementation scope

November 29, 2026. This is an AI mathematical audit, not expert or formal verification.

## Exact statement

Fix a model instance and K finite designs. For each design k the N outer terms
X_ki are independent, have mean mu_k equal to its nominal EIG, and lie in a
known common interval of length R. Designs may share randomness. The N2 outcome
averages conditional on independently drawn theta count as ONE outer term each;
they are not N*N2 independent outer terms. Evidence must be exact here. A biased
NMC evidence estimate needs a separate bias/error term, as in Proposition 8.

Let r_k be the exact empirical KL-robust minimum of its N terms at any common
radius chosen from the same data, with 0 <= eps_hat <= eps_bar_N almost surely.
Let numerical scores satisfy |r_tilde_k-r_k| <= eta_N uniformly in k, and choose
r_tilde within t_N of its maximum. For delta in (0,1), put

h = R sqrt(log(2K/delta)/(2N)), p = R sqrt(eps_bar_N/2).

Then, with probability at least 1-delta,

max_k mu_k - mu_selected <= 2h + p + 2 eta_N + t_N.

The blog's 2h+2p bound is also valid for exact optimization but is looser.
If every numerical score is an upper approximation r_k <= r_tilde_k <= r_k+eta_N,
the numerical contribution improves from 2 eta_N to eta_N.

## Proof

Hoeffding plus a union bound gives |mean_k-mu_k| <= h simultaneously.
For the empirical uniform weights u and any q with KL(q||u)<=eps_hat,
Pinsker gives TV(q,u)<=sqrt(eps_hat/2). The expectation difference of values
in an interval of length R is at most R TV(q,u). Thus

mean_k-p <= r_k <= mean_k

simultaneously for every admissible data-selected radius, with no additional
union bound or independence assumption on calibration. For k* maximizing mu:

mu_k* <= mean_k*+h <= r_k*+p+h
        <= r_tilde_k*+eta_N+p+h
        <= r_tilde_selected+t_N+eta_N+p+h
        <= r_selected+2eta_N+t_N+p+h
        <= mean_selected+2eta_N+t_N+p+h
        <= mu_selected+2h+p+2eta_N+t_N.

This proves the claim. If eps_bar_N=1/(2N), fixed K,R, and eta_N,t_N->0,
regret converges to zero in probability. On a fixed finite-state channel with
exact evidence, this applies to the Exp 19/20 formula because lambda_hat is
capped at one, hence eps_hat=lambda_hat^2/(2N)<=1/(2N).

## Realizable family and exact truth

The channel interpolation always returns v in [0.02,0.98]. Each likelihood entry
is between 0.005 and 0.985. With a uniform prior on eight states, evidence is at
least the own likelihood divided by eight, so each log ratio is at most log(8)
and at least -log(197). Therefore the GLOBAL common interval length
R=log(8)+log(197)=log(1576) works, including clipped tails. The previously quoted
3.9--5.2 range should not be used as a global certificate without proving it.
The exact conditional-outcome average has the same interval and is unbiased
for the realized channel's EIG, not for a target passed through interpolation.
Exp 20 explicitly evaluates the realized EIG. Exp 18/19 used target EIG;
this difference is small in ordinary draws but was not zero by construction.

## Numerical scope

src/q01_selection.robust_mean_batch returns a feasible tilted mean, hence an
upper approximation to the exact robust minimum in exact arithmetic. It uses a
fixed number of bisection iterations. A proof for an ideal exact optimizer does
not automatically prove a bound for a fixed-precision implementation at every
arbitrarily large N. The theorem therefore explicitly includes eta_N.
A practical certificate can bracket the primal feasible mean from above and the
dual objective mean from below, refine until their gap <= eta_N, and choose
eta_N->0. The companion research/verify_prop13.py checks this independently on
representative arrays, including the radii and sampling size of the test, using
a dual lower bound. It does not retroactively change the frozen Exp 20 kernel.

## Total cost and offline development

Exp 20 preserves the reference protocol K*N*N2*(T+1), all methods share its traces,
and the radius needs zero additional likelihood queries. The implementation
caches finite tables; it does NOT execute that many distinct likelihood calls.
An exact enumeration baseline is available and cheap on this tiny model. Thus
this is evidence about robustifying a specified sampling estimator, not a claim
of computational superiority over all available experimental-design algorithms.
Offline pilots are method-development history and must be disclosed; they are
not automatically per-instance calibration costs. If a deployment retunes a
constant on each new instance, that work must be counted. Exp 19/20 do not.

## A total rule and an explicit reference oracle

The historical scripts have an undefined 0/0 case when all empirical SDs coincide.
`src/radius_rules.py` defines radius zero on that event, preserves the old formula
otherwise, and exposes a selector with score interval width eta_N=N^-2 by default.
This completes the mathematical rule on all finite valid trace arrays. It does
not silently replace the frozen Exp 20 historical implementation. Formula agreement,
constant-trace handling and selected-score intervals were checked independently.

`research/verify_reference_cost.py` executes the stated likelihood-oracle protocol
on a deterministic small example: one own-likelihood query and eight evidence
queries for each outcome. It checks that its score agrees with the cached score.
Thus the experiment's score law can be generated by an algorithm with exactly
the declared likelihood budget. This is an algebraic equivalence argument,
not a measurement of cached implementation calls. Both distinctions are retained.
