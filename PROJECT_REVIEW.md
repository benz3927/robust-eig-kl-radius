# Project review — December 3, 2026

## Completed

- Consolidated presentation generation into `presentation/build.py`, with editable text, speaker notes and figures. Archived the earlier workflows instead of deleting research history.
- Preserved the final deck byte-for-byte (SHA-256 `741a1a2d09c184198f8d718a5491b05245f6564684357673facd035f99873e7b`). A private rebuild passed package, layout, font and reimport checks; slide text and notes match the final deck.
- Passed 13 unit tests, including Gaussian KL identity, invalid inputs, rank calibration, primal/dual agreement, returned-radius behavior and the counterexample.
- Passed six saved-data audits: Exp 14, Exp 15, Exp 20, transfer results, Proposition 13 numerical checks and reference-budget accounting. These ran in an isolated copy; confirmation simulations were not rerun and historical result files were preserved.
- Parsed project Python sources and checked installed dependency compatibility. Raised the NumPy requirement to 2.0 because the code uses `np.trapezoid`.
- Added input validation to legacy dual and Gaussian-pivot functions. Valid-input formulas are unchanged.
- Updated the handoff to the current deck and restricted research claim.

## Limits

Passing audit scripts and numerical examples does not prove every theorem. The proof assumptions remain essential; Theorem 11 is a corrected sketch, and independent human mathematical review is still needed. No novelty claim or general solution to Q01 is certified here.

Exp 20's benefit is an average on its fixed mixture and budgets, with a reference-oracle cost convention. Exp 15 remains unconfirmed. Transfer failures and the pharmacokinetic fixed-radius advantage must remain visible. The pharmacokinetic quadrature comparison is diagnostic, not a rigorous integration-error bound. Its plotted percentage intervals scale absolute-gain intervals by an observed baseline, rather than quantify full ratio uncertainty.

Native PowerPoint behavior was not checked. The build depends on the Codex Artifact Tool runtime, as documented in the presentation README. No publication, commit or push was performed by this audit.

Machine-readable saved-data checks: `results/project_audit_2026-12-03.json`.

## Subsequent clarity edit

A later December 3 editorial pass revised the slide wording and speaker scripts, and simplified the main blog. The deck hash above describes the earlier cleanup audit. See `ai_log/2026-12-03_clarity_readability.md` for the later changes and checks. Research result files and the full research archive were preserved.
