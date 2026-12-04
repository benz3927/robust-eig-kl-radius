# Q01 project handoff — December 3, 2026

Team: Shangqing Wei, Jiawei Zheng, Benjamin Zhao. The team discussed the project together; Claude and Codex assisted with generation and checking. Human proof approval has not been established by this audit.

## Current files

- `presentation/output/08_Wei_Q01.pptx`: current 10-slide Rutgers deck with speaker notes (13-minute talk).
- `presentation/README.md`: the single active build workflow; older workflows are archived.
- `presentation/REHEARSAL.md`: current explanation and rehearsal guide.
- `docs/index.html`: concise blog; `docs/full.html`: detailed research record.
- `PROJECT_REVIEW.md`: scope and limits of the December 3 audit.

## Defensible claim

Proposition 13 establishes conditional consistency for the tested capped rule under its stated finite-design, bounded-score and estimator assumptions. Exp 20 supports an average equal-reference-budget benefit over zero and the prespecified fixed radii on one fixed problem mixture at two budgets. This is a restricted solution candidate, not a general calibration method or an expert-verified solution.

The oracle budget is a reference algorithm's likelihood-evaluation cost; the cached implementation avoids repeated evaluations. Exp 15 failed its planned confirmation criterion. Exp 21 shows transfer failures. In the pharmacokinetic tests, the plug-in rule improves over zero but fixed radii do better. Exp 23 supplies the current slide's 21–27% regret reduction. Those exploratory results do not satisfy Proposition 13's bounded-unbiased assumptions automatically.

The Gaussian finite-sample radius is a separate correctly specified Gaussian-prior result. The counterexample rules out strict improvement everywhere, not useful improvement under additional conditions. Theorem 11 remains a corrected sketch.

## Remaining review

Have teammates check the proofs, assumptions, budget interpretation and explanation. Open the final deck in PowerPoint on the presentation computer. Rehearse the 10-slide flow and distinguish nominal simulation error from prior misspecification. No new simulations or human reviews are claimed by this handoff.
