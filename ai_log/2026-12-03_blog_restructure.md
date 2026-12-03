# AI log: blog restructure — December 3, 2026 (Claude)

**Ben asked:** the blog is too long (about 13,500 words); trim it, answer the main question clearly, move the rest to an appendix.

**What I did.**
- Copied the page as it was to docs/full.html ("full research record"), unchanged except for a banner. Nothing was deleted.
- Rebuilt docs/index.html as a short version, about 5,400 words: abstract, a "short answer to Q01" table, problem, background, AI process and reflection (unchanged), six results parts, conclusions (unchanged), a pointer to the full record, references.
- Reused existing text for Prop 12, the "why it helps" part, Prop 13, budget accounting, Exp 20, the transfer tests, the AI section and the conclusions. New text: the abstract, the short-answer table, part 4.1 (summary of the failed tests with the Exp 15 table), the description of the tested rule, and connecting sentences.
- Old section references in reused text now point to the full record. Links to anchors that are not on the short page go to full.html.

**Checks.** HTML tags balanced on both pages. Numbers in the new text copied from the existing blog (Exp 15 table; 2.5%; 21 to 27%). Not yet viewed in a browser at the time of writing.

**Not changed.** No results, proofs or experiments. The deck was not changed.

## Subsequent Codex review — December 3, 2026

Checked the short page and the full record locally, including lower-half Exp20,
application content and conclusions. Desktop/mobile browser checks found no MathJax
errors, broken images or page-level horizontal overflow. Static internal/cross-page
anchors and local file links passed. Compared the archived article against commit
821a302: its article content is preserved exactly. The archive was not edited.

Tightened the short abstract to say affine rather than genuine worst-case EIG,
require gains over zero AND prespecified fixed radii, and distinguish strict
universal benefit from class-specific benefit. Restored exact-evidence,
independence, numerical-error and reference-cost qualifications in the summary.
Removed an unsupported statistical-indistinguishability sentence; limited the
random-channel negative result to tested radii. Stated the Gaussian-model spread
assumptions and nonnegative lambda cap, qualified the schedule-equivalence claim,
and repaired an accidental reference to the blog instead of the survey's Section6.1.
No results, experiments or proof derivations were changed or rerun. Live URL was
not retrievable through the web tool; browser checks used local files. These new
wording edits are local/uncommitted, not yet on the published page.

## Deck shortened to 11 main slides (Claude, during the team call)

Ben said the deck was too long. Reordered presentation/output/Q01_Final_Project_Current.pptx with python-pptx; no slide content changed.
- Main (11): title, what Q01 asks, EIG and the robust criterion, AI-assisted research, counterexample, failed confirmation, tested rule, consistency, Exp 20, drug model, what we can claim.
- Then the reference slide, then backups. Four former main slides moved to the backups and got "Backup:" in the title: literature, why radius selection is difficult, cost convention, what verification changed.
- Page numbers updated. Checked in a LibreOffice render, not in PowerPoint.
- presentation/build_deck.mjs was NOT updated; a rebuild from it restores the 15-slide order. REHEARSAL.md and SLIDES_OUTLINE.md still describe 15 main slides.

## Deck rebuilt in the Rutgers template (Claude, during the team call)

Ben asked for 12 slides, the name Q01_Final_Project.pptx, no appendix, and the Rutgers theme used in his Regression deck.
- Removed the nine backup and appendix slides. They remain in git history.
- Rebuilt the 12 slides on the Rutgers template taken from the Regression deck (rolling-validation-overfitting/slides/rolling_validation_slides_RU_10.pptx). Script: presentation/build_rutgers_deck.py (it needs that template file and the previous deck for the speaker notes, so it is a record, not a one-command build).
- Wording made plainer after a teammate said the material was hard to follow. Numbers are unchanged. The Exp 15 table now shows all four comparisons (the earlier slide showed two).
- Speaker notes carried over from the previous deck, slide for slide.
- The drug-model figure is the white-background Exp 23 figure from docs/figures.
- Checked in a LibreOffice render only. Codex's build scripts (build_deck.mjs, finalize_deck.mjs) still produce the old dark deck.
