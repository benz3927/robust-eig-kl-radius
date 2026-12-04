# Clarity and readability review — December 3, 2026

The user asked for slides and blog explanations that make sense without too much jargon.

## Changes

- Kept the reordered 12-slide Rutgers structure and the team's named speaker blocks.
- Simplified the open-problem framing and explained why noisy scores make radius selection difficult. Removed the absolute claim that cross-validation is impossible.
- Distinguished the approximate robust score from genuine worst-case EIG, and simulated application data from patient observations.
- Rewrote speaker scripts in spoken language, with native Notes/Sources formatting. Defined regret, nats, the test statistic and the reference-cost interpretation.
- Added a blood-sampling example, reading route and glossary to the main blog. Explained p/q, likelihood, KL, EIG, regret and simulation budgets before relying on them.
- Added step-by-step main-experiment instructions, simplified statistical explanations and shortened the conclusion. The full Proposition 13 statement and proof remain available in an expandable technical section. The historical full research record was not edited.
- Corrected the blog's Exp 15 process sentence: duplicated same-seed executions count as one dataset. Existing disclosures remain.
- Fixed the active build's stale image/table positions after the earlier reordering. Tables now belong to slides 6 and 10; scientific charts still read saved result files.

## Checks

Rendered and visually inspected all 12 slides, then repaired crowded text and checked affected slides again. The final build passed package, layout/font and reimport checks. Verified every saved slide text block and every spoken notes script, and confirmed both tables retain their original values. Browser checks passed on desktop and mobile with no MathJax errors, missing images or page overflow. Checked local links and anchors in both blog versions. The result-table numbers, figure sources and Proposition 13's proof text are unchanged.

Private build receipt and comparison details are under presentation/.build/; run `python presentation/build.py --check` in the documented Codex runtime to regenerate checks. This was an editorial review, not a new experiment or proof verification. No native PowerPoint display check, human proof approval, commit or push was performed.

The new presentation supersedes the deck hash recorded by the earlier cleanup audit. That audit remains a record of its earlier checks, not an identity claim about this later revision.
