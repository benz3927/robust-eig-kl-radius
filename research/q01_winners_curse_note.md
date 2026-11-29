# Q01 note: when can a positive radius help selection? (Nov 29, 2026)

Status: new, written by Claude, **not yet reviewed by a person**. Exploratory. No claim here is a confirmation.

## Question

Exp 12 to 15 found only tiny gains from a positive radius. Is that an accident of the test class, or is there a reason?

## Model

- K designs. Design k has nominal EIG mu_k and score spread sigma_k.
- The score is X_k = mu_k + s_k Z_k, with s_k = sigma_k / sqrt(N) and Z_k independent standard normal.
- By Theorem 1 of the blog, the robust score with radius eps is about X_k - sigma_k sqrt(2 eps) = X_k - lam s_k, with lam = sqrt(2 eps N). So eps = lam^2 / (2N).
- Class assumption (exchangeable): mu_k are iid N(m, tau^2) and independent of the sigma_k. The sigma_k are known and not all equal.
- V(lam) = E[mu of the selected design]. Zero radius is lam = 0.

This is a model of the selection step. It ignores the NMC bias and the error in the estimated spread.

## Proposition 9 (model result)

Let w_k = tau^2 / (tau^2 + s_k^2), and let f_k, F_k be the density and distribution function of N(m, tau^2 + s_k^2). Then

V'(0) = sum over pairs with s_k > s_j of (s_k - s_j)(w_j - w_k) * integral of (x - m) f_k(x) f_j(x) prod_{l not k,j} F_l(x) dx.

(a) If K = 2, V is an even function of lam, so V'(0) = 0. A small radius gives no first-order gain.
(b) If K >= 3, V'(0) > 0. So some positive radius gives strictly higher expected nominal EIG than zero radius, at the same cost.

Proof sketch.
- E[mu_k | X_k = x] = m + w_k (x - m) (normal shrinkage). So V(lam) = E[m + w_{k*}(X_{k*} - m)].
- Raise lam by a small amount. The choice changes only when two designs k, j lead and are nearly tied, X_k - X_j in (0, lam (s_k - s_j)) with s_k > s_j. The choice moves from k to j. The change in value is (w_j - w_k)(x - m) at the tie point x. Integrating over the tie density gives the formula.
- Each factor (s_k - s_j)(w_j - w_k) is positive. The product f_k f_j is symmetric about m.
- K = 2: reflect all scores about m. This maps the rule with lam to the complement of the rule with -lam, so V(lam) = V(-lam).
- K >= 3: the factor prod F_l(x) is increasing, so it gives more weight to x > m. The integral is positive.

Meaning: this is the optimizer's curse (Smith and Winkler 2006). With three or more candidates the leader is usually above average, and a noisier leader is more overestimated. A spread penalty corrects in the right direction.

Numerical check: the formula matches a finite difference of V to 9 digits (K = 3, 10) and gives 0 for K = 2. See experiments/16_gaussian_score_model.py.

## Size of the gain (numerical, exact quadrature; not proved)

sigma_k evenly spaced on [0.5, 2], tau = 1.

| K | N | best eps | gain / zero-radius regret |
|---|---|---|---|
| 2 | any | 0 | 0 |
| 3 | 16 | 1.2e-3 | 1.0% |
| 3 | 256 | 5.0e-6 | 0.07% |
| 10 | 4 | 0.15 | 13% |
| 10 | 16 | 1.3e-2 | 5.5% |
| 10 | 64 | 9.1e-4 | 1.6% |
| 10 | 256 | 5.9e-5 | 0.42% |
| 30 | 16 | 2.9e-2 | 9.9% |

- When N goes up 4 times, the best radius goes down about 16 times. So the best radius is about c / N^2. This is smaller than the statistical radius z^2/(2N) of Theorem 2.
- The gain is about (1/N) times the zero-radius regret. It matters only when the budget is small and there are many designs.
- Every fixed radius helps at small N and hurts at large N (same table file). This agrees with Prop 8: a fixed positive radius is not consistent.

Heuristic reason for the rates: near a tie the prior is locally flat, so a shift costs about lam^2 / N. The gain comes only from the tilt of the prior and is about lam / N^(3/2). The best lam is then about N^(-1/2).

## What this explains

- Exp 12 to 15 used K = 2 designs. Part (a) says the first-order effect is absent for two designs under exchangeability. The Exp 12 to 15 class was not exchangeable (three fixed models), so this is an explanation by analogy, not a derivation.

## What happens with real EIG scores (exploratory)

Random class: each design is a random 4-state, 4-outcome channel with random strength. Real NMC scores, N2 = 10.

- K = 2: every positive radius was worse than zero at N = 30, 60, 120 (z from -3 to -22).
- K = 10, N = 30: no radius was better than zero; larger radii were clearly worse.
- Reason found: in this class, corr(EIG, sd_p(d)) = 0.85 across designs. Stronger designs have larger spread. The model assumption "mu independent of sigma" fails, and the penalty acts against the better designs.

## Honest summary for Q01

1. The sign of the benefit depends on how EIG and spread are linked across the designs of the class. Independent or negative link and K >= 3: a small radius helps. Positive link: it hurts.
2. Under the favourable assumption the gain is second order: best radius about c/N^2, gain about 1/N of the regret.
3. So a nominal-benefit theorem needs a class assumption about that link. Without it the benefit branch of Q01 is false for some natural classes (the random channel class above).
4. This does not solve Q01. It is a candidate structural explanation of why the benefit branch is hard.

## Not done

- Proof of the N^(-2) rates.
- Estimated spreads and NMC bias in Prop 9.
- A data-driven radius. An empirical-Bayes rule that estimates tau from the spread of the scores is the natural candidate.
- Any confirmation run. A numerical claim from this note needs its own plan, written before the run.

## Related work read for this note

- Smith and Winkler (2006), The optimizer's curse, Management Science 52(3).
- Gotoh, Kim and Lim (2021), Calibration of distributionally robust empirical optimization models, Operations Research 69(5). arXiv 1711.06565.
- Anderson and Philpott (2022), Improving sample average approximation using distributional robustness, INFORMS J. Optimization.
- Van Parys, Mohajerin Esfahani and Kuhn (2021), From data to decisions: distributionally robust optimization is optimal, Management Science 67(6). arXiv 1704.04118.
I read abstracts and summaries of these, not the full proofs.

---

# Addendum, same day: the three open items

Status: written by Claude, **not reviewed by a person**. Model level and exploratory. Notation as above, u = N^(-1/2).

## Proposition 10 (rate, with constants). Derivation; remainder bounds not written out.

Let phi, Phi be the standard normal density and distribution function. Define
- a_K = integral of phi(z)^2 Phi(z)^(K-2) dz,  J_K = integral of z phi(z)^2 Phi(z)^(K-2) dz,
- A = (J_K / tau^2) * sum over pairs of (sigma_k - sigma_j)^2 (sigma_k + sigma_j),
- B = (a_K / (2 tau)) * sum over pairs of (sigma_k - sigma_j)^2.

Then for lam of order u:  V(lam) - V(0) = lam A u^3 - lam^2 B u^2 + smaller terms. So

- best lam ~ (A / 2B) N^(-1/2),
- best radius eps* ~ A^2 / (8 B^2 N^2),
- best gain ~ A^2 / (4 B N^2),
- zero-radius regret ~ a_K (K-1) sum sigma_k^2 / (2 tau N).

Derivation.
1. Linear term: take the exact V'(0) of Prop 9 and let u -> 0. Then f_k -> N(m, tau^2) density and w_j - w_k ~ u^2 (sigma_k^2 - sigma_j^2)/tau^2. This gives A u^3.
2. Quadratic term: at leading order a wrong choice needs the two best designs to be within O(u). For a pair with true gap g > 0 the loss is g * P(wrong). The gap density near 0 is flat, equal for both orders of the pair, with total a_K / tau per pair. With c = lam (sigma_k - sigma_j)/rho and rho^2 = sigma_k^2 + sigma_j^2, the pair regret is u^2 rho^2 (a_K/tau) * integral_0^inf t [Phi(c - t) + Phi(-c - t)] dt = u^2 (a_K / 2 tau)(rho^2 + lam^2 (sigma_k - sigma_j)^2). The integral equals (1 + c^2)/2 exactly. Summing gives the regret formula and B.
3. For K = 3: a_3 = 1/(4 sqrt(pi)) and J_3 = 1/(4 sqrt(3) pi), in closed form.

Check against exact quadrature (results/17_rates.txt): at N = 4096 the formulas for lam*, gain and regret agree with the exact values to 3 or 4 digits for K = 3, 10, 30. The agreement improves as N grows, as an asymptotic formula should.

What is missing for a full proof: a uniform bound on the "smaller terms" (three-way near ties and the next term of the gap density).

## Estimator bias

Add a bias b_k to each score, independent of mu. The leading pair cost becomes (a_K / 2 tau) * sum over pairs of (lam u (sigma_k - sigma_j) - (b_k - b_j))^2. So

- best lam u = slope_b + A/(2BN), where slope_b = sum (sigma_k - sigma_j)(b_k - b_j) / sum (sigma_k - sigma_j)^2,
- in words: sqrt(2 eps*) is the regression slope of bias on spread across designs, plus the small curse term,
- gain over zero radius ~ B (lam_b + lam_c)^2 / N. This is first order when the slope is not zero.

Check: with b_k = 0.5 s_k, exact best lam = 0.841 = 0.500 (bias) + 0.341 (curse). Predicted gain 2.17e-3, exact 2.08e-3.

Limits. A radius can remove only the part of the bias that is proportional to spread. Direct bias correction would remove more, but it is not a radius rule. In real EIG the bias is also linked to the EIG itself, and then it can help selection (seen in Exp 12). That case is not covered.

## Estimated spreads

Simulation, K = 10 (results/17_adaptive_rule.txt), gain as a share of zero-radius regret:

- Gaussian traces. Estimating the spread costs gain at small N (tau = 0.5, N = 8: 13.1% with the true spread, 4.8% with the estimate). For N >= 64 the loss is small (5.26% vs 4.94%; 1.67% vs 1.65%).
- Skewed traces (gamma, skewness 1). The estimated spread gives a larger gain than the true spread: 18.1% vs 5.9% at N = 16, and 5.5% vs 1.4% at N = 64.
- Reason (derived, checked roughly): for skewed samples the sample spread is positively correlated with the error of the sample mean. Subtracting it acts as a control variate. Var(mean - c * sd_hat) = (sigma^2/N)(1 - c*skew + c^2 (kurt - 1)/4). This adds A_skew = skew * (zero-radius regret * N) to A, and it works for K = 2 also. Predicted gain at N = 64 for the lam used: 6.1%; simulated 5.5%.

So the first-order coefficient has four parts: optimizer's curse (K >= 3), skewness of d(theta), the link between EIG and spread (either sign), and the bias slope.

## A data-driven radius rule (model level)

Rule, fixed before the run:
- tau_hat^2 = max(variance of the K scores - mean of sd_hat_k^2 / N, 1e-12),
- lam_hat = min(1, (J_K / a_K) * R_hat / (tau_hat sqrt(N))), R_hat = sum D^2 S / sum D^2 over pairs of sd_hat,
- eps_hat = lam_hat^2 / (2N).

It uses only the scores. It does not use the skewness or bias terms.

Result, 4,000,000 paired replicates per cell, tau in {0.5, 1, 2}, N in {8, 16, 64, 256}:
- Against zero radius: better in 11 of 12 cells. Worse in one (tau = 2, N = 8: -0.75%). At tau = 2, N = 64 the gain is not clear (z = 1.5).
- Against fixed radii 0.01, 0.05, 0.2: better than all three in every cell with N >= 64. At N = 8 and 16 the best fixed radius often beats it (for example tau = 1, N = 16: fixed 0.01 gives +4.5%, the rule +2.3%).
- Every fixed radius becomes much worse than zero as N grows (fixed 0.01 at N = 256: -50% to -68%).

Reading: in this model, on the range N >= 64 and tau in {0.5, 1, 2}, the rule beats zero and the three fixed radii, with gains of 0.1% to 3.5% of the regret. This is the shape of Q01's benefit condition, in a model. It is not a result about real EIG estimators, it was not pre-registered, and consistency follows only heuristically (eps_hat is of order N^(-2) when tau_hat is bounded away from 0).

## Still not done

- Remainder bounds for Prop 10.
- A test on real EIG scores. It must use a class where the four parts above are measured first, and a plan written before the run.
- Adding the skewness and bias terms to the rule.

---

# Addendum 2, same day: Theorem 11 (local asymptotic benefit) and pilots on real scores

Status: proof sketch by Claude, **not reviewed by a person**.

## Setting

- K >= 3 designs. For design k the score is the mean of N independent, bounded, unbiased terms (unbiased for the EIG; for example evidence by enumeration). Term spread sigma_k, not all equal.
- Local exchangeable class: EIG of design k is mu0 + tau0 * xi_k / sqrt(N), with xi_k iid N(0,1), independent of the noise and of which design has which spread.
- Rule: robust empirical score with eps_N = lam^2 / (2N).

## Theorem 11

Let V_G(lam) be the value function of the Gaussian model (Prop 9) with s_k = sigma_k, tau = tau0, m = 0. Then

sqrt(N) * (E[EIG of selected design] - mu0) -> V_G(lam).

Consequences.
(a) Benefit over zero radius: there is lam_bar > 0 such that for 0 < lam < lam_bar the limit is larger than V_G(0) (Prop 9b).
(b) Benefit over any fixed radius eps > 0: if the population robust values at the base point have a unique best design, the fixed-radius rule picks that design with probability -> 1, so its limit is 0. And V_G(lam) > V_G(0) > 0.
(c) Consistency on a fixed instance: eps_N -> 0, so Prop 8 applies.

Proof sketch.
1. Given xi, the K standardized scores sqrt(N)(X_k - mu0) converge to independent N(tau0 xi_k, sigma_k^2) (CLT for bounded triangular arrays). The sample spreads converge to sigma_k.
2. For bounded samples and eps = O(1/N), the empirical robust mean is X_k - sigma_hat_k sqrt(2 eps) + O(1/N) (Theorem 1 of the blog applied to the empirical distribution). So sqrt(N)(robust score - mu0) converges to N(tau0 xi_k, sigma_k^2) - lam sigma_k.
3. The argmax is continuous except at ties, which have probability 0 in the limit. So the selected index converges in distribution.
4. sqrt(N)(EIG selected - mu0) = tau0 * xi_selected, bounded by tau0 * max |xi_k|, which is integrable. Dominated convergence gives the limit of the expectation.
5. V_G(0) > 0: given the other designs, the chance that design k is selected increases with xi_k, so E[xi_k 1{k selected}] > 0.
6. (b): for fixed eps the robust scores converge to different population values, so one design wins with probability -> 1, and E[xi of a fixed design] = 0.

## What the theorem does not give

- The class depends on N. It describes budgets matched to the difficulty of the instance (EIG gaps of the size of the noise). It is not a fixed class with all budgets.
- lam_bar depends on the class (spreads, tau0, K). The rule needs a constant below it.
- It is a limit. The pilots show the limit is approached slowly.

## Pilots on real simulated EIG scores (exploratory; results/18_pilot.txt)

Class of the Exp 18 plan. Gaussian limit: best lam = 1.53, limit gain 7.8% of regret.

- Zero radius: sqrt(N) * value = 0.1766, 0.1766, 0.1761 at N = 60, 120, 240. Limit 0.1772. Good agreement.
- Rule with lam0 = 1.53: gain over zero = -4.0%, -0.6%, +3.4%, +4.9% of regret at N = 60, 120, 240, 480. The scaled gain sqrt(N) * gain was -0.0036, -0.0006, +0.0031 at N = 60, 120, 240; its limit is +0.0071. The rule is worse than zero at N = 60 and better from N = 240.
- Reason for the slow approach (not analysed in detail): terms of relative size N^(-1/2), such as the link between EIG and spread inside each type and the skewness of the terms.
- Pilot 2: lam0 = 1.0 gave +4.3% (z = 6.8) at N = 240 and +5.5% (z = 7.1) at N = 480. It beat fixed 0.01 at both. Fixed 0.05 and 0.2 were far worse than zero in pilot 1.

These pilots chose lam0 and the budget range. They are not a test. The frozen plan is research/q01_plan_exp18.md.
