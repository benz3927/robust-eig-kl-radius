> **Historical guide for the earlier 21-slide deck.** The active Rutgers deck has 12 slides.
> Use [RUTGERS_REVIEW.md](RUTGERS_REVIEW.md) for its current outline and key terms.

# Presentation rehearsal

**Current deck:** `output/Q01_Final_Project.pptx`. Earlier files are retained
for history and contain obsolete conclusions. Updated November 30, 2026.

**Team:** Shangqing Wei, Jiawei Zheng, Benjamin Zhao discussed the project jointly.
No individual coding, proof or checking roles are assigned here.

Use slides 1–15 for the main talk, slide 16 for references, and 17–21 only as optional
backups. Target 17–19 minutes; do not try to cover every blog experiment.

## Opening, about 45 seconds

“Our question is how to choose the KL radius in robust expected information gain.
The assignment asks for consistency and a benefit over zero and prespecified fixed
radii at equal likelihood work. We have a restricted solution candidate: a
conditional consistency argument and a positive test on one fixed constructed
class. A pharmacokinetic pilot shows larger gains over zero, but fixed radii do
better there. We will distinguish those results and explain what checking changed.”

## Flow and timing

| Slides | Purpose | Time |
|---|---|---:|
| 1–4 | Question, source, EIG versus affine REIG | 4 minutes |
| 5–8 | AI process, obstacles, counterexample, failed test | 4 minutes |
| 9–12 | Tested rule, same-rule consistency, cost, Exp 20 | 5 minutes |
| 13 | Application and failed transfer | 2 minutes |
| 14–15 | AI lessons and current conclusion | 2–3 minutes |

Do not present a full derivation on the main slides. Explain that the radius
subtracts a penalty, the shrinking cap supplies consistency, and benefit must
still be tested. Speaker notes contain assumptions, numbers and source paths.
The team can choose its speaking split during rehearsal.

## Essential distinctions

- **Nominal EIG:** the criterion at the selected design under the reference prior.
- **REIG:** worst affine score in a prior KL ball, not genuine worst-case EIG.
  Population REIG minus epsilon is the useful bound for priors inside the ball.
- **Prop 13:** exact-evidence, bounded unbiased outer terms; finite designs;
  numerical errors must vanish. It does not directly prove the PK NMC pilot.
- **Exp 20:** same mixture at N240/480, equal cell weights, 72,000 instances,
  all four predeclared one-sided comparisons pass. Individual cells can lose.
  The plan was locally frozen with hashes, not pushed before execution.
- **Cost:** Exp 20 uses a reference-oracle charge equivalent to cached scores;
  exact enumeration is cheap on that model. Exp 22 counts actual own/inner density
  evaluations. External reference accuracy is an assessment issue, not free tuning.
- **PK:** simulation of the source application, not patient data; plain NMC,
  not trained VNMC/ACE. Quadrature convergence is not a rigorous error bound.
- **Counterexample:** rules out strict improvement everywhere, not Q01's
  requirement of improvement on some class.
- **Review:** AI audits and numerical checks are not expert or formal verification.
  Do not invent teammate approval; update that status only after actual review.

## Questions to prepare

1. Why does a restricted class count? Q01 permits a nondegenerate class and budget
   range, controlled experiments, and no uniform dominance requirement.
2. Why not exact enumeration? It is preferable for the tiny finite model; the
   test isolates the effect on the specified sampling estimator.
3. Did adaptation help? Not over the simple schedule in the tested favorable
   family; fixed choices performed better in the PK pilot.
4. What failed? Keep Exp15's NOT CONFIRMED verdict; do not replace it with Exp20.
5. What is next scientifically? Design-dependent estimator bias and ranking,
   application-family testing, and equal-budget reallocated zero controls.
6. When to stop? When the claim, assumptions, evidence and remaining gap can be
   explained clearly; another experiment alone does not establish a solution.

## Slide 13 source alignment

Slide 13 uses Exp23 throughout: figure, gain values, and the rounded 21–27%
regret reduction. Exp22 is a separate earlier pilot with 25–27% reduction. Do not
quote Exp22 percentages while pointing at Exp23 data. The slide figure is generated
by `presentation/make_pk_slide.py`; run it before rebuilding the deck.
