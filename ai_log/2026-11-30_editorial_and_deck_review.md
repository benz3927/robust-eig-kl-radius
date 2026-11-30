# Editorial review and presentation synchronization

November 30, 2026. User asked for general suggestions, edits and fixes.
No experiments or algorithmic results were changed or rerun.

- Tightened the reflection: distinguish difficulty defining a satisfactory answer
  from a claim that the research question has no right answer; exploratory work
  informs reasoning without being independent confirmation of selected ideas.
- Added a short reading route rather than deleting the failed-experiment record.
- Corrected stale discussion: the models are not all one-dimensional, and the
  source pharmacokinetic benchmark has now been tested with plain NMC.
- Removed claims that the radius benefit is always small or explained entirely
  by the Gaussian optimizer's-curse model. Kept the biased PK estimator separate.
- Updated future work to acknowledge tests already completed. Added direct links
  to existing proof/code/result files and the official PMLR paper page.
- Updated the existing local deck source and its main conclusions using the
  presentation skill and the local Artifact Tool fallback already used in this
  project after prior live-session failures. Preserved design, slide count,
  editable tables, old source deck and backup material. Current deck has fifteen
  main slides, one reference slide and five backups. Speaker-note timings total
  approximately 17.8 minutes, plus optional references/questions.
- Replaced obsolete main-story material with the actual same-rule proof, failed
  Exp15, positive fixed-class Exp20, and application/transfer limitations.
- Updated rehearsal guide, outline and README to identify the current deck.
- Inspected changed slides individually and checked against the prior full-deck
  scan. Package/layout/font and first-party reimport checks are required before
  promoting the final file. Browser checks found no MathJax errors, broken images
  or page-level desktop/mobile horizontal overflow. Native PowerPoint UI was not
  tested. No claim of expert review or teammate approval was added.

The new local edits and deck are uncommitted; no push or external message was sent.

## Later the same morning (Claude)

Two deck edits that Codex and Claude both suggested and Ben asked for. Made directly in
presentation/output/Q01_Final_Project_Current.pptx with python-pptx.
- Slide 9: added a lead line on why a small radius can help (a lucky overestimate of a noisy design), and a spoken caveat in the notes.
- Slide 13: replaced the two-row table with docs/figures/23_pk_transfer.png. The figure is from Exp 23; the quoted 25 to 27% is from Exp 22. The notes say so.
- Checked both slides in a LibreOffice render. Not checked in PowerPoint.
- presentation/build_deck.mjs was NOT updated. Rebuilding from it will lose these two edits.
