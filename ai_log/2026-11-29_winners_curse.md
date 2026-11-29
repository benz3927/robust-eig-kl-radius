# AI log: winner's-curse analysis of the benefit branch — November 29, 2026 (Claude)

**Prompt from Ben:** keep trying; read papers; research what makes sense.

**Generate.** Read the DRO calibration literature (Gotoh-Kim-Lim; Anderson-Philpott; Van Parys et al.; Smith-Winkler). Idea: design selection from noisy scores is the optimizer's curse, and the REIG penalty is a spread penalty. Wrote a Gaussian score model and derived V'(0) (Prop 9 in research/q01_winners_curse_note.md).

**Check.** Exact quadrature of V(lam). The derivative formula matches a finite difference to 9 digits. K = 2 gives zero, K >= 3 positive, as derived.

**Refine.** The numbers showed the best radius falls like 1/N^2 and the gain is about 1/N of the regret. I had expected a 1/N radius. I gave a heuristic reason; it is not proved.

**Verify against the real problem.** Ran real NMC scores on a random channel class (exploratory, fixed seeds). Result was the opposite of the model: positive radii hurt. Found the cause: EIG and spread are strongly positively correlated (0.85) in that class, so the model's independence assumption fails.

**Failed expectation, recorded.** I expected K = 10 to show a gain with real scores. It did not.

**Status.** Not reviewed by a person. Exploratory only. Q01 not solved. The K = 10 run was stopped after the first budget because it was slow; the K = 2 run was stopped after three budgets.

## Second session, same day (Ben: "can you do these")

**Generate.** Derived the leading terms of V(lam) - V(0): linear term from Prop 9, quadratic term from a pair near-tie calculation (the integral is exactly (1 + c^2)/2). Got eps* ~ A^2/(8 B^2 N^2) with explicit A, B.
**Check.** Exact quadrature at N up to 4096 agrees to 3 or 4 digits for K = 3, 10, 30.
**Refine (my first bias formula was wrong).** I predicted best lam = bias slope only. The exact optimum was 0.841, not 0.500. The missing part was the curse term 0.341; the two add. Corrected formula checked.
**Surprise.** With skewed traces, the estimated spread gave a larger gain than the true spread. Cause: sample sd acts as a control variate for the sample mean. Derived the variance formula; prediction 6.1% vs simulated 5.5%.
**Data-driven rule.** Plug-in rule written before the run. Better than zero in 11 of 12 cells; better than all fixed radii for N >= 64; often worse than the best fixed radius at N = 8, 16. Reported as is.
**Status.** Model level, exploratory, not reviewed by a person. Q01 not solved.

## Third session, same day (Ben: "keep going")

**Generate.** Looked for a version of the benefit claim that can be proved for real estimators. On a fixed class the gain is of order N^(-2), below the accuracy of the CLT, so a proof would need Edgeworth expansions. On a local class (EIG gaps of order N^(-1/2)) the Gaussian model is the exact limit. Wrote Theorem 11 with a proof sketch.
**Check on real scores.** Built a class of 8 channel types with equal base EIG and different spread; real simulated (theta, y), evidence by enumeration, the repo's KL-robust mean. Zero radius matched the limit to 3 digits.
**Failed expectation.** With the limit-optimal lam0 = 1.53 the rule was WORSE than zero at N = 60 (-4.0%, z = -5.0) and tied at N = 120. It was better only from N = 240. The limit is approached slowly.
**Refine.** Second pilot (new seed) with lam0 in {0.5, 1.0, 1.53}: all beat zero at N = 240 and 480; 1.0 was best. All beat fixed 0.01.
**Verify (pending).** Wrote a frozen plan (research/q01_plan_exp18.md) with lam0 = 1.0, N = 240 and 480, new seed. Not run. Ben must push the plan first.
**Status.** Not reviewed by a person. Q01 not solved.

## Fourth session, same day (Ben: "is it false, can you disprove it")

**Generate.** Looked for an exact counterexample to the universal benefit claim. Found a pathwise one: a better design with noisy scores against a worse design with constant scores. Any radius can only move the choice toward the worse design (Prop 12).
**Check.** One simulation with the repo's robust mean: zero cases where the robust rule picked A and zero radius did not, in 200000 replicates. I stopped the other radii because the run was slow.
**Scope.** This disproves the universal reading only. Q01 as written asks for one class, so it is not disproved. Not reviewed by a person.
