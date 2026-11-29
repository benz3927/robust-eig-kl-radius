# AI log: winner's-curse analysis of the benefit branch — November 29, 2026 (Claude)

**Prompt from Ben:** keep trying; read papers; research what makes sense.

**Generate.** Read the DRO calibration literature (Gotoh-Kim-Lim; Anderson-Philpott; Van Parys et al.; Smith-Winkler). Idea: design selection from noisy scores is the optimizer's curse, and the REIG penalty is a spread penalty. Wrote a Gaussian score model and derived V'(0) (Prop 9 in research/q01_winners_curse_note.md).

**Check.** Exact quadrature of V(lam). The derivative formula matches a finite difference to 9 digits. K = 2 gives zero, K >= 3 positive, as derived.

**Refine.** The numbers showed the best radius falls like 1/N^2 and the gain is about 1/N of the regret. I had expected a 1/N radius. I gave a heuristic reason; it is not proved.

**Verify against the real problem.** Ran real NMC scores on a random channel class (exploratory, fixed seeds). Result was the opposite of the model: positive radii hurt. Found the cause: EIG and spread are strongly positively correlated (0.85) in that class, so the model's independence assumption fails.

**Failed expectation, recorded.** I expected K = 10 to show a gain with real scores. It did not.

**Status.** Not reviewed by a person. Exploratory only. Q01 not solved. The K = 10 run was stopped after the first budget because it was slow; the K = 2 run was stopped after three budgets.
