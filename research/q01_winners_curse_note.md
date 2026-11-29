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
