# Presentation rehearsal

**Team:** Shangqing Wei, Jiawei Zheng, Benjamin Zhao. The team discussed the project jointly.

Use slides 1–15 for the main talk. Slide 16 is references. Slides 17–21 are optional
backups. Aim for 17–19 minutes, leaving time to pause and explain.
The PowerPoint contains fuller speaker notes and sources on every relevant slide.

## Opening, about 45 seconds

“Our question is how to choose the KL radius in robust expected information gain.
The assignment asks for two things: eventual preservation of nominal design
quality, and an improvement over zero and fixed radii at equal computational work.
We establish the first under finite-design, bounded-likelihood assumptions. Our
controlled experiment does not establish the second. We will show both the
progress and the failed confirmation, and how verification changed our approach.”

## Flow and timing

| Slides | Purpose | Time |
|---|---|---:|
| 1–4 | Question, literature, EIG/REIG distinction | 4 minutes |
| 5–8 | AI workflow, named obstacles, two illustrations | 4 minutes |
| 9–11 | Earlier heuristic, capped rule, consistency | 4 minutes |
| 12–13 | Full work accounting and fresh-seed result | 3 minutes |
| 14–15 | Concrete AI lessons, limitations and next steps | 2–3 minutes |

Slide 16 is available for references. Backups: 17 baseline check, 18 asymptotic
sampling calibration, 19 finite-sample Gaussian calibration, 20 consistency proof,
21 Gaussian pivot. Use a backup only if asked, or replace a main illustration
with it during rehearsal rather than extending the timed talk.

The team can split these sections however it prefers. Do not claim separate
coding or proof-checking roles that have not been confirmed.

## Essential explanations

- **Nominal EIG:** information expected under the reference model. The core
  assignment measures this at the selected design.
- **REIG:** the minimum of an affine approximation over a prior KL ball. It is
  not the true worst-case EIG. In particular, REIG alone is not a lower bound
  for every prior in the ball; REIG minus the radius is a valid population bound.
- **Radius role:** distinguish sampling error from uncertainty about the actual
  prior. A real-data prior-fitting theorem changes the information available.
- **Consistency:** the finite-design proof needs both inner and outer effort to
  grow, bounded positive likelihoods, and controlled optimization error.
- **Budget:** each procedure gets K*N*N2*(M+1) likelihood evaluations. Both
  complementary estimators reuse evaluated likelihoods. The new radius adds
  arithmetic, but no model calls. More-inner baseline: N/2 and 2M+1.
- **Experiment 12:** exact EIG is evaluated externally after all choices. The
  rule never receives it. All 36 exploratory pilots are retained; the chosen
  pilot was retested with fresh seeds and two disclosed neighboring models.

## How to explain the negative result

The base model's optimal-choice rate changed from 63.87% to 64.24%. Its nominal
EIG gain is 0.000055 nats with an adjusted normal-approximation Monte Carlo
interval from -0.000014 to 0.000125. That interval includes zero. All three
main-budget models have the same inconclusive comparison against zero radius.
A fixed radius 0.05 has a slightly better point estimate on the base model.
Do not call a small positive point estimate a confirmed advantage.

This comparison is more useful than another favorable plot: it tests the actual
criterion in the assignment and shows the discrepancy heuristic is insufficient.

## Likely questions

**Have you solved Q01?**
No. We have a conditional consistency argument and supporting results, but the
required equal-work benefit remains unestablished. The proofs use standard tools
and have not had expert or formal verification.

**Why is the cap needed?**
It ensures the robust score approaches nominal EIG when sampling effort grows.
Our proof works for any data-dependent radius below a vanishing cap. It does not
show the discrepancy term is optimal.

**Why compare to a different inner/outer allocation?**
A calibration method should compete with spending the same model budget on a
more accurate zero-radius estimate. Equal N and M alone may hide extra work.

**Could exact enumeration beat your new benchmark?**
Yes. These small channels admit cheap reference calculations. The test compares
the declared simulation-estimator class, not every possible algorithm. This is a
limitation and a reason to test realistic benchmarks next.

**What does the Gaussian theorem add?**
A finite-sample KL-containment radius when real parameter observations come from
an unknown Gaussian. The rank method has marginal coverage over data and fresh
calibration randomness. Its bound can be zero at small n. It is a side result,
not a solution to the nominal-simulation task.

**What did AI get wrong?**
The initial ambiguity set, several claims wider than the evidence, and optimistic
interpretations of pilot results. Definitions, independent numerical optimization,
closed forms and a fresh-seed comparison caught these errors.

**What would you do next?**
Improve the allocation/discrepancy method, freeze it before evaluation, test on
untouched models with the same full budget, then extend to continuous designs.

## Submission facts from the later announcement

- Presentation: December 7, 2026, 15–20 minutes.
- Blog: December 11, 2026, publicly accessible GitHub-hosted link.
- The announcement explicitly values obstacles, failures, intermediate progress,
  and the AI generate/check/refine/verify process.
- Files in this folder are local. Updating GitHub Pages requires a commit and push.
