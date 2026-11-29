# Q01: when can a positive radius help design selection?

Written November 29, 2026 by Claude. **Not yet reviewed by a person.** Each result has a status label. Process history is in `ai_log/2026-11-29_winners_curse.md` and `ai_log/2026-11-29_confirmation_exp18.md`.

## Summary

- **No universal benefit (Prop 12, exact).** There is a class where every radius rule is at most as good as zero radius on every sample.
- **Benefit needs a class assumption.** The sign depends on how EIG and score spread are linked across designs.
- **Under a favourable assumption a small radius helps (Prop 9), but the gain is small (Prop 10).** Best radius about c/N^2 on a fixed class.
- **Limit theorem for real estimators (Theorem 11, proof sketch).** On a local class the schedule eps_N = lam^2/(2N) beats zero and every fixed radius in the limit.
- **Two pre-registered runs on real simulated EIG scores (Exp 18, Exp 19): CONFIRMED** on one class family, N = 240 and 480. Gain about 3 to 4% of the regret. A per-instance estimate of the radius adds nothing over the schedule 1/(2N).
- **Q01 is not solved in general.** This is a partial answer to its benefit condition.

## 1. Setup and model

- K designs. Design k has nominal EIG mu_k. Its score is the mean of N per-sample terms with spread sigma_k.
- Robust score with radius eps: about (mean) - sigma_k * sqrt(2 eps) (Theorem 1 of the blog). Write lam = sqrt(2 eps N), so eps = lam^2/(2N).
- Gaussian score model: X_k = mu_k + s_k Z_k, s_k = sigma_k/sqrt(N). Select argmax of X_k - lam s_k. V(lam) = E[mu of the selected design].
- Exchangeable class: mu_k iid N(m, tau^2), independent of the sigma_k; sigma_k not all equal.

## 2. Proposition 12: no universal benefit

Status: exact, three-line proof.

Two designs. A has the higher EIG. B has per-sample scores that are all equal (zero spread). Let any rule choose eps >= 0 in any way.

Claim: on every sample the robust rule selects A only if zero radius selects A.

Proof.
1. The empirical distribution is in every KL ball around itself, so the robust score of A is at most its sample mean.
2. The samples of B are equal, so every reweighting has the same mean. The robust score of B equals its sample mean.
3. So a change of choice can only go from A to B, and it loses EIG(A) - EIG(B) > 0.

Consequences.
- No radius rule beats zero radius on every nondegenerate class.
- Mirror class (B better): every positive radius is at least as good as zero on every sample.
- This monotonicity argument does not establish statistical indistinguishability of favorable and unfavorable classes. A benefit result must state its model class. See `research/q01_prop12_realizable_example.md` for an actual eight-state EIG construction and the shared tie-breaking convention.

Check (one setting): N = 60, 200000 replicates, eps = 0.0005, the repo's robust mean. Zero radius picked A in 63.99%, the robust rule in 54.78%, and never when zero radius did not.

## 3. Proposition 9: a small radius helps for K >= 3 in the exchangeable model

Status: model result; proof sketch; formula checked to 9 digits against exact quadrature.

With w_k = tau^2/(tau^2 + s_k^2) and f_k, F_k the density and distribution function of N(m, tau^2 + s_k^2):

V'(0) = sum over pairs with s_k > s_j of (s_k - s_j)(w_j - w_k) * integral of (x - m) f_k f_j prod_{l != k,j} F_l dx.

- K = 2: V is even in lam, so V'(0) = 0. No first-order gain.
- K >= 3: V'(0) > 0. Some positive radius beats zero.

Proof sketch.
- E[mu_k | X_k = x] = m + w_k (x - m), so V(lam) = E[m + w_{k*}(X_{k*} - m)].
- A small increase of lam changes the choice only when the two leading designs are nearly tied; the choice moves to the lower-spread design, and the value changes by (w_j - w_k)(x - m).
- K = 2: reflecting the scores about m maps the rule with lam to the complement of the rule with -lam.
- K >= 3: prod F_l is increasing, so it puts more weight on x > m.

Meaning: the optimizer's curse (Smith and Winkler 2006). With several candidates the leader is usually above average, and a noisier leader is overestimated more.

## 4. Proposition 10: size of the gain

Status: derivation; remainder bounds not written; constants checked against exact quadrature (3 to 4 digits at N = 4096 for K = 3, 10, 30).

Let a_K = integral of phi^2 Phi^(K-2), J_K = integral of z phi^2 Phi^(K-2) (standard normal), and

- A = (J_K/tau^2) * sum over pairs of (sigma_k - sigma_j)^2 (sigma_k + sigma_j),
- B = (a_K/(2 tau)) * sum over pairs of (sigma_k - sigma_j)^2.

For lam of order N^(-1/2): V(lam) - V(0) = lam A N^(-3/2) - lam^2 B / N + smaller terms. So

- best radius eps* ~ A^2/(8 B^2 N^2),
- best gain ~ A^2/(4 B N^2),
- zero-radius regret ~ a_K (K-1) sum sigma_k^2/(2 tau N).

Derivation of the quadratic term: a wrong choice needs the two best designs within O(N^(-1/2)). The gap density near 0 is flat. With c = lam (sigma_k - sigma_j)/rho, rho^2 = sigma_k^2 + sigma_j^2, the pair regret is proportional to the integral of t [Phi(c - t) + Phi(-c - t)] over t > 0, which equals (1 + c^2)/2 exactly.

Reading: the gain is about 1/N of the regret. It is large only with many designs and a small budget (K = 10: 13% at N = 4, 1.6% at N = 64). Every fixed radius helps at small N and hurts at large N.

## 5. Other first-order effects

Status: model level; each checked by one calculation or simulation.

- **Estimator bias.** With bias b_k independent of mu, the best lam/sqrt(N) = slope of bias on spread across designs + A/(2BN). Check: predicted 0.500 + 0.341, exact 0.841. A radius removes only the part of the bias proportional to spread. Bias linked to the EIG itself is not covered.
- **Estimated spreads.** Gaussian terms: a loss at small N (13.1% to 4.8% at N = 8), almost none for N >= 64.
- **Skewness.** For skewed terms the sample spread is correlated with the error of the sample mean, so subtracting it reduces noise: Var(mean - c sd_hat) = (sigma^2/N)(1 - c skew + c^2 (kurt - 1)/4). This works for K = 2 also. Simulated: 18.1% gain against 5.9% at N = 16.
- **Link between EIG and spread.** On a random channel class corr(EIG, spread) = 0.85 and every positive radius was worse than zero (K = 2: z from -3 to -22). This is the Prop 12 direction.

## 6. A plug-in data-driven rule (model level)

Status: exploratory simulation, 4,000,000 paired replicates per cell.

- tau_hat^2 = max(variance of the K scores - mean of sd_hat_k^2/N, 1e-12); lam_hat = min(1, (J_K/a_K) R_hat/(tau_hat sqrt(N))); eps_hat = lam_hat^2/(2N).
- Against zero radius: better in 11 of 12 cells; worse at tau = 2, N = 8.
- Against fixed 0.01, 0.05, 0.2: better than all three for N >= 64; often worse than the best fixed radius at N = 8, 16.
- Tested on real EIG scores in Exp 19 (Section 8b).

## 7. Theorem 11: local asymptotic benefit for real estimators

Status: proof sketch. **Correction:** see `research/q01_local_limit_corrected.md` for feasible truncated perturbations, the exact-inverse requirement and the additional unique-base-winner condition for each fixed-radius comparator. The latter is essential; the unconditional zero-limit claim below must be read with that assumption.

Setting: K >= 3; scores are means of N independent, bounded, unbiased terms with spreads sigma_k, not all equal; EIG of design k is mu0 + tau0 xi_k/sqrt(N) with xi_k iid N(0,1) independent of the noise and of the spreads; eps_N = lam^2/(2N).

Claim: sqrt(N) (E[EIG selected] - mu0) -> V_G(lam), the Gaussian-model value with s_k = sigma_k, tau = tau0, m = 0.

Consequences.
- (a) For 0 < lam < lam_bar the limit exceeds V_G(0): benefit over zero radius.
- (b) A fixed eps > 0 selects one fixed design with probability -> 1 (if the population robust values have a unique best), so its limit is 0 < V_G(0) < V_G(lam).
- (c) eps_N -> 0, so Prop 8 gives consistency on a fixed instance.

Proof sketch: CLT for the standardized scores given xi; robust mean = mean - sd_hat sqrt(2 eps) + O(1/N) for bounded samples; the argmax is continuous except at ties; tau0 max|xi_k| dominates; V_G(0) > 0 because the selection chance of k increases with xi_k.

Limits.
- The class depends on N: it describes budgets matched to the difficulty of the instance.
- lam_bar depends on the class.
- It is a limit, and it is approached slowly (next section).

## 8. Exp 18: real simulated EIG scores on a local class

Class: 8 design types, 8 prior states, 4 outcomes, equal base EIG 0.12, spreads 0.14 to 0.29, tau0 = 0.188, N2 = 10, evidence by enumeration, the repo's KL-robust mean. Code: `experiments/local_class_18.py`, `experiments/18_run.py`.

Pilots (exploratory; `results/18_pilot.txt`).
- Zero radius matched the Gaussian limit to 3 digits.
- lam0 = 1.53 (limit-optimal): gain over zero = -4.0%, -0.6%, +3.4%, +4.9% of regret at N = 60, 120, 240, 480. Worse than zero at N = 60.
- lam0 = 1.0 was best at N = 240 and 480. The pilots chose lam0 = 1.0 and the range N >= 240.

Confirmation (plan `research/q01_plan_exp18.md`, pushed as db57ef7 before the run; one run; seed 20261210; `results/18_confirmation.json`): **CONFIRMED**.

| Rule eps = 1/(2N) against | Mean gain (nats) | z |
|---|---|---|
| zero radius | +0.000222 | +9.1 |
| fixed 0.01 | +0.000412 | +14.8 |
| fixed 0.05 | +0.001921 | +46.8 |
| fixed 0.2 | +0.004055 | +81.1 |

Gain over zero: 4.6% of regret at N = 240, 4.1% at N = 480. All fixed radii were worse than zero at both budgets.

Limits: constant tuned by pilots on the same class; local class; N < 240 excluded; small gain.

## 8b. Exp 19: per-instance plug-in radius on real scores

Rule of Section 6, unchanged. Class of Exp 18 at difficulty scales 1 and 2; N = 240, 480. Plan `research/q01_plan_exp19.md`, pushed as df70db0 before the run; one run; seed 20261211; `results/19_confirmation.json`. **CONFIRMED.**

| Plug-in rule against | Mean gain over four cells (nats) | z |
|---|---|---|
| zero radius | +0.000139 | +5.5 |
| fixed 0.01 | +0.000591 | +19.6 |
| fixed 0.05 | +0.002759 | +56.8 |
| fixed 0.2 | +0.005708 | +91.2 |

- Rule minus the schedule 1/(2N): z = 0.03. The rule is at its cap in 99% of instances at scale 1 and 74% at scale 2. The per-instance estimate adds nothing over the schedule.
- Per-cell gain over zero: 3.4%, 4.2%, 3.2% of regret, and 0.3% (z = 0.2) for scale 2 at N = 480.

## 8c. Check against the wording of Q01

A second AI review named three gaps. Answers:

**Proposition 13 (audited conditional consistency).** For the exact-evidence estimator, finite K,
independent unbiased outer terms in a common interval of length R, and radius at most eps_bar_N,
regret is at most 2R sqrt(log(2K/delta)/(2N)) + R sqrt(eps_bar_N/2) + 2 eta_N + t_N.
Here eta_N bounds numerical robust-score errors and t_N is design optimization tolerance.
Both tested rules have eps_bar_N=1/(2N). Consistency follows on each fixed instance when numerical
tolerances vanish. See `research/q01_prop13_audit.md` for the full proof and implementation scope.
A global range R=log(1576), valid even in clipped tails, replaces the unsupported global use of 3.9--5.2.

**Numerical audit.** 48 primal/dual checks passed with maximum gap below 1e-13.
The separate `src/robust_certificate.py` supports a requested numerical interval width;
80 further comparisons passed at width 1e-10. Floating-point checks are not formal verification.
The frozen experiment solver is unchanged.

**Cost qualification.** The 172,800/345,600 figures are reference-protocol likelihood charges;
actual code caches finite tables, so these are not measured actual-call counts. All rules share traces
and calibration has zero extra queries. Offline development pilots are distinct from per-instance tuning;
Exp 18 pilot costs are not automatically charged per deployment. Exact enumeration is cheap here and
no superiority to exact enumeration is claimed.

**Truth correction and fixed class.** Exp 18/19 assess target EIG, which differs slightly from realized
channel EIG because of clipping/interpolation. Exp 20 assesses realized channels and uses exact tau
values {0.0086,0.0121,0.0172,0.0243} at both budgets. This clarification was frozen before execution.
The benefit claim averages over random instances and the declared settings, not every instance.

## Files

- `experiments/16_gaussian_score_model.py`, `16_random_class_explore.py`; `results/16_*`
- `experiments/17_rates.py`, `17_adaptive_rule.py`; `results/17_*`
- `experiments/local_class_18.py`, `18_run.py`; `results/18_class.txt`, `18_pilot.txt`, `18_confirmation.json`

## Related work (abstracts and summaries read, not full proofs)

- Smith and Winkler (2006), The optimizer's curse, Management Science 52(3).
- Gotoh, Kim and Lim (2021), Calibration of distributionally robust empirical optimization models, Operations Research 69(5).
- Anderson and Philpott (2022), Improving sample average approximation using distributional robustness, INFORMS J. Optimization.
- Van Parys, Mohajerin Esfahani and Kuhn (2021), From data to decisions: distributionally robust optimization is optimal, Management Science 67(6).

## Exp 20: same fixed class, independent prospective follow-up

**CONFIRMED.** Equal mixture tau={0.0086,0.0121,0.0172,0.0243}, unchanged at both budgets; 72,000 instances. Exact realized EIG assessment. Primary weights 1/8, all four z>1.645 required.

- Against zero: mean gain +0.000115210, SE 0.000017652, z=6.527.
- Against fixed 0.01: mean gain +0.000634674, SE 0.000021689, z=29.263.
- Against fixed 0.05: mean gain +0.002795204, SE 0.000034777, z=80.375.
- Against fixed 0.2: mean gain +0.005708976, SE 0.000044374, z=128.655.

Plan clarification and hashes frozen locally before execution, not externally registered. No rerun. See `results/20_fixed_class/confirmation.json`, independent review, provenance manifest, and blog Section 5.11. Cost convention and numerical-solver qualifications above still apply. Human review remains outstanding.
