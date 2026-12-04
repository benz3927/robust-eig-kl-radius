# Targeted timing and wording changes — December 4, 2026

The user authorized the targeted changes from the current-version review.

- Shortened the spoken scripts from approximately 1,730 to 1,530 words using the same count method: exclude speaker labels, pointing cues and Sources. This removes exactly 200 whitespace-delimited words. Retained the concrete example, definitions, pointing cues, speaker handoffs, scientific assumptions and limitations.
- Restored slide 8's reference likelihood budget wording. Its notes explain likelihood evaluations and cached tables, and distinguish the charged reference algorithm from wall-clock time.
- Replaced “the gain is real” with “The planned test supports a small average gain on this family.”
- Corrected the rehearsal guide's count and timing. Targets total 12:35, with 4:30 for Ben, 3:45 for Garvey and 4:20 for Will. These are estimates. A timed rehearsal is required to establish actual speaking duration.
- Fixed the awkward opening sentence in blog Section 2. No equations, proofs or result values changed.

The presentation build passed package, layout/font and reimport checks. All saved speaker paragraphs were verified against the editable source. Slide 8 was visually inspected and fits; the other nine slides are pixel-identical to their prior checked renders. The local blog passed desktop/mobile checks, with no MathJax errors, missing images or page overflow.

The initial LibreOffice PDF export substituted fonts, so it was set aside. Direct Artifact Tool PDF export failed because its runtime lacked Worker. The delivered PDF instead contains the checked slide renders at double resolution, composed with ReportLab. All ten pages were rendered with Poppler and visually inspected. This PDF is a static image-based copy; use the editable PowerPoint for native text and speaker notes. The source renders avoid the substitute-font export. Private scripts and checks are in presentation/.build/.

Updated final files: presentation/output/08_Wei_Q01.pptx and presentation/output/08_Wei_Q01.pdf. No research experiments were rerun, no expert proof approval is claimed, and no commit or push was performed. Native PowerPoint display remains unchecked.

## Merge by Claude (same day)

Ben asked for a merge of this pass with the earlier readability pass. Slides 1–8 notes: kept the accuracy changes above (softened gain claim, reference likelihood budget and cached tables, the more exact gap sentence) and restored joined spoken sentences, plain wording, the small/large epsilon intuition and the three-part roadmap. Removed spoken jargon (information term d, marginal outcome probabilities, literal distance ball, density formula). Slides 9–10 notes and all visible slides unchanged from this pass. About 1,660 spoken words; targets recomputed. Not rebuilt with the Artifact Tool; edited with python-pptx and captured. A timed rehearsal is still needed.
