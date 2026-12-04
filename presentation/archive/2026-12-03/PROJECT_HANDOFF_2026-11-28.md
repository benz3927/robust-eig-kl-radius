# Q01 project handoff — November 28, 2026

**Team:** Shangqing Wei, Jiawei Zheng, Benjamin Zhao. Contribution statement:
joint project discussion, with Claude and Codex assisting generation and checking.

## Ready to review

- `presentation/output/Q01_Final_Project_Revised.pptx`: editable final deck, 15 main
  slides, one reference slide, five optional backups, speaker notes.
- `presentation/REHEARSAL.md`: a 17–19 minute flow and likely questions.
- `docs/index.html`: revised local research blog with team names, scope tables,
  new consistency proof, controlled experiment, assumptions and retained failures.
- `src/q01_selection.py`, Exp 12, the confirmation plan and all pilot/confirmation
  data: the new attempt at the assigned nominal-simulation task.
- `src/finite_sample.py`, Exp 11 and Proposition 7: the earlier finite-sample
  Gaussian-prior side result.

## The correct research claim

We establish a conditional nominal-consistency result for a finite candidate set
and finite outcome alphabet with bounded positive likelihoods, shared-inner NMC,
increasing N and M, a shrinking common radius cap, and controlled optimization
error. This proof uses standard tools and has not had expert/formal verification.

We do NOT establish Q01's other requirement: a reliable nominal-quality benefit
over zero and fixed radii at the same total likelihood-evaluation work. The
fresh-seed confirmation preserved the small positive point estimate, but adjusted
intervals against zero include zero on all three main models. The Gaussian
real-data theorem is a separate restricted result, not a solution to that core.

## What was checked

- Seven numerical/budget/calibration tests pass with unittest.
- Exp 12: 36 retained exploratory pilots, then 20,000 fresh-seed repeats for each
  of three main channel models, plus two larger-budget exploratory settings.
  Equal model-likelihood budgets include all traces required for the radius.
- Independent SLSQP primal comparisons check the new empirical KL optimizer.
- Reran experiments 00–06 and 10 in an isolated copy. All exited successfully.
  Nine CSVs (including the sensor intervals and regret) matched saved results
  within 1e-11. This session did not rerun the long 07–09 coverage studies.
- The original 17-slide deck was inspected at full size; the revised deck was scanned in full and all new/changed slides inspected at full size. The package, geometry,
  slide count, fonts, three native tables and first-party reimport checks pass.
  Preview checks do not establish native PowerPoint behavior; rehearse in the app.
- Local Chrome rendered the blog's math without MathJax errors and loaded every
  figure. Checked desktop and 390px mobile width; fixed page-level overflow.
- Proofs and simulations remain distinct. No novelty or complete-solution claim.

## Suggested final preparation

1. Rehearse the editable deck together and decide speaking handoffs.
2. Ask Hu about the consistency assumptions and the interpretation of the
   equal-work negative result. This is recommended expert feedback, not a
   prerequisite silently assumed completed.
3. If the team accepts the local changes, commit and push them to update Pages.
4. Confirm the public blog link serves the updated text after Pages deploys.
5. Presentation: Dec 7. Public GitHub blog submission: Dec 11, per the later
   announcement. Slide-upload instructions were to be supplied separately.

Nothing in this handoff commits, pushes, publishes, messages the team, or submits
coursework. The live slide editor could not start; the delivered deck is the
validated local PowerPoint fallback.

## November 29 follow-up

Exp 13's original 25 summary rows were reproduced. The rule has small adjusted
positive gains over zero in two of five tested models, but does not establish a
joint gain over the declared zero and fixed baselines. The original spread
prediction used true d spread, whereas the implemented penalty uses noisy traces;
their orderings can reverse. The blog now distinguishes them and removes any
inference of safety from a nonsignificant loss. The deck's Exp 12 findings remain
unchanged and explicitly refer to that experiment.
