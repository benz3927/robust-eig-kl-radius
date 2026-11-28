# AI session — 2026-11-28 — Consistency, equal work, and presentation

**Assistant:** Codex. **User request:** improve the project, attempt the actual open
problem, revise the blog and create a clear presentation aligned to the assignment.
**Team supplied by user:** Shangqing Wei, Jiawei Zheng, Benjamin Zhao. The user
confirmed joint discussion, not separate implementation roles.

## What changed

- Added `src/q01_selection.py`: one common, capped discrepancy radius built from
  complementary NMC/PCE traces. Both estimators reuse the own/inner likelihood
  evaluations. No exact EIG or actual-prior observations enter the selector.
- Added Proposition 8: a finite-design nominal-regret bound under finite outcomes
  and bounded positive likelihoods. Hoeffding controls shared inner evidence and
  outer averages; Pinsker controls robustification uniformly below a shrinking
  cap. Both N and M must grow. This is a standard-tool argument, no novelty claim.
- Added Exp 12 with explicitly equal likelihood budgets, a stronger zero-radius
  allocation comparator, multiplicity-adjusted paired-gain intervals, raw choices,
  cost metadata, all failures and a frozen confirmation plan.
- Reorganized the blog around the assigned consistency/benefit target, with clear
  status tables. Preserved Gaussian prior containment as a side result.
- Added all three names and joint-discussion contribution wording. Did not publish
  the contact email visible in the group screenshot.
- Created a 17-slide PowerPoint: 14 main slides, one reference slide, two optional
  proof appendices, and speaker notes. The live presentation editor failed twice,
  so used the prescribed local Artifact Tool fallback, not python-pptx. Removed
  the empty cloud deck created during the failed live attempt.
- Added a rehearsal guide and synchronized the outline and README.

## Exploration versus confirmation

Explored 36 channel pairs, 300 repeats each. The pilot construction deliberately
made channels close in reference EIG; exact references helped construct/evaluate
the benchmarks, not tune the per-run selector. Kept every pilot outcome in
`results/pilot/12_channel_search.json` and the generator in
`research/q01_channel_pilot.py` (run from repo root with `PYTHONPATH=.`).

Picked pilot case 30, froze `research/q01_confirmation_plan.json`, then tested
20,000 disjoint-seed repeats on the base and two declared neighbors. Also tested
two larger budgets with 3,000 repeats each, labeled exploratory. Main methods
all receive exactly B=7200 density evaluations. The alternative zero allocation
uses N/2 and 2M+1, retaining the same cost. Scalar post-processing time is outside
this model-evaluation metric. The tiny finite channels also permit cheap exact
enumeration; this study compares the declared sampling-estimator class.

**Negative confirmation retained:** on the base model, rule-minus-zero nominal
EIG gain is 0.0000555 nats. The 18-comparison Bonferroni normal-approximation
Monte Carlo interval includes zero. The analogous interval includes zero on all
three main models. Fixed epsilon .05 has a slightly better point estimate.
Therefore the benefit branch of Q01 remains unestablished. This is not presented
as a complete solution or a uniform method improvement.

## Verification and corrections

- Seven tests pass: independent SLSQP primal comparison, zero/saturation limits,
  translation/scale invariance, exact uniform-channel control, counted budget,
  bounded traces, common-radius cap, and one-sided calibration input/interval counts.
- Tightened `eps_stat` to require n positive integer and alpha in (0,1/2). The old
  squared normal-quantile formula silently produced the wrong tail for alpha>.5.
- Fixed `eig_interval` to use the actual count of each side when lengths differ.
  Existing equal-length experiment formulas are unchanged.
- The first presentation-figure generator failed because numpy sanitizes decimal
  dots in CSV field names. Preserved the names explicitly and reran successfully.
- Full-size visual inspection of all 17 slide renders. Package, slide count,
  geometry, fonts, native tables and first-party reimport validation pass.
- Local headless Chrome: 431 rendered math containers, zero MathJax errors, no
  broken images. Fixed existing mobile horizontal overflow by containing tables,
  long inline math and code. Desktop and 390px viewport have no page overflow.
- Theorems are ordinary mathematical arguments, not expert-reviewed or formally
  verified. Simulations support them rather than proving them.

See the final handoff for regression-run outcomes. No commits, pushes, messages
or course submissions were performed in this session.

Final regression outcome: experiments 00–06 and 10 all exited successfully in an isolated copy; nine CSVs matched saved data within 1e-11. Did not rerun the long 07–09 coverage experiments in this session. Final deck has 17 slides and 17 note parts; saved hash and validation summary are in presentation/verification.json.

## Presentation follow-up from the pasted review

Added explicit literature, obstacles, and concrete AI-lessons slides, plus an
asymptotic-calibration backup. Moved the baseline and Gaussian side result into
the backup section to keep 15 main slides and a 17–19 minute target (21 total,
including references and five optional backups). Fixed the blog's Section 6.2
anchor and synchronized rehearsal/outline/handoff notes. Verified the Huan–Jagalur–
Marzouk survey's April 2026 arXiv revision, Section 6.1, and Abdulsamad et al.'s
November 2026 abstract. Their objectives/scopes differ; no exhaustive novelty
claim is made. Sources are in the blog and slide notes. No numerical experiment
or research claim changed. New deliverable is Q01_Final_Project_Revised.pptx;
the prior deck is retained. Nothing committed or pushed.
