# AI session — 2026-11-28 — Finite-sample Gaussian prior radius

**Tool:** Codex. **Request:** inspect the existing project and actually attempt to close a gap in radius calibration.

## What changed

Added `src/finite_sample.py` and Exp 11. The existing Gaussian-prior MLE result was asymptotic and its KL-containment coverage was poor at small n. For real iid observations from an unknown univariate Gaussian prior, the reverse KL to its Gaussian MLE has a parameter-free distribution:

T_n = (log(V/n) + (n + Z²)/V - 1)/2,
Z ~ N(0,1), V ~ chi²(n-1), independently.

A deterministic radius follows by bounding Z² and both tails of V with a union bound and maximizing over the resulting rectangle. A sharper randomized radius uses the kth order statistic of B independent pivots; exchangeability gives exact marginal containment k/(B+1). B=999, k=950 yields 95% in the ideal model. This is an application of classical pivots and Monte Carlo ranks, with no novelty claim.

On the containment event, Go & Isaac eq. 10 plus data processing transfers it to the simultaneous population bound EIG(q,design) >= max(0, REIG(fitted,design,eps) - eps). No uncontrolled numerical error is covered by that theorem.

## Independent checks

- Derived the pivotal identity algebraically and compared against direct Gaussian KL from raw datasets at n=2,5,10,30 and three distinct means/scales.
- Checked the deterministic rectangle bound on a dense grid, input validation, and the Monte Carlo order-statistic rank.
- Ran 20,000 independent containment trials per n, for n=2,3,5,10,30,100,300. Fresh calibration draws were used for every trial.
- At n=10: asymptotic coverage 0.84675, rank coverage 0.9518. At n=30: 0.9160 versus 0.9502. Full CSV includes binomial Monte Carlo uncertainty intervals.
- Negative control: q uniform with variance 1, Gaussian MLE fitted to its data, n=300, 5,000 trials. Rank-radius containment was 0%; Gaussian correctness is essential.
- Inspected the generated figure. Added Proposition 7 with complete ordinary written proof, assumptions, results, and limitations to the local blog.

## Limits and provenance

This is not a solution for arbitrary priors, arbitrary misspecification, or simulation-only information. Observations must be real draws of the parameter population, not draws from the fitted prior or merely outcomes y. The rank guarantee averages over data AND calibration randomness; a frozen calibration seed does not give a conditional guarantee. The deterministic alternative avoids that randomization distinction but is conservative. Exact quantile arithmetic and ideal random draws underlie the statistical proofs; implementation uses ordinary floating point and pseudorandom generators. The proofs are not Lean-verified or expert-reviewed.

Sources consulted: Go & Isaac (2022), https://proceedings.mlr.press/v180/go22a/go22a.pdf ; Dufour, Khalaf & Beaulieu, Appendix A on Monte Carlo ranks, https://cirano.qc.ca/files/publications/2003s-33.pdf ; Cheng & Iles (1983), classical finite-sample location-scale confidence regions, https://stat.cmu.edu/technometrics/80-89/VOL-25-01/v2501077.pdf . Search did not establish novelty.

No files were committed or pushed. Earlier experiments were not rerun in this session.

## Follow-up: aligning the write-up with what is proved

At the user's request to make the project correct, updated the local blog abstract,
added a target/assumption/status table, and aligned the results summary, discussion,
README and slide outline. Sampling guarantees are asymptotic; the rank guarantee
is marginal over data and fresh calibration randomness. The combined radius is
only a heuristic. Both finite-sample methods can give trivial zero EIG lower
bounds at small sample sizes; there is no universal practical threshold at n=30.

Also made mathematical conditions explicit: alpha in (0,1/2) for the one-sided
normal-quantile argument, nondegenerate estimator variances in Theorem 3, and a
positive finite interior optimizer plus functional-delta-method conditions in
Proposition 5 (with the function d held fixed). Replaced Theorem 1's undocumented
Taylor remainder constant by a valid conservative bound using the tilted third
central moment, bounded by (2B)^3. These edits do not constitute expert or formal
verification of the entire theory section. No experimental numbers were changed.

## Full course formulation supplied later

The user then supplied the full Q01 text. Its operational core requires both
nominal-design consistency using nominal simulations only and an equal-total-work
regime of benefit versus zero and fixed radii, including tuning and validation.
This is more specific than the broad question used in our earlier discussion.
Added an explicit requirements/status table to the blog and aligned the README
and slides. Prop 7 changes the data-access assumptions and is a side result;
Prop 6 does not prove the assigned nominal-simulation task impossible. Existing
coverage and matched N/M experiments are insufficient to claim Q01 solved.
No experiments or mathematical results changed in this documentation update.
