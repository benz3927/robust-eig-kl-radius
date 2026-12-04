# AI log: presentation folder cleanup and project audit — December 3, 2026

**Ben asked Codex:** clean up the presentation folder, and check everything in the project.

## What Codex did before it ran out of usage

- Moved the earlier deck scripts, figures and notes into `presentation/archive/2026-12-03/`.
- Made one active workflow: `presentation/build.py`, `build.mjs`, `figures.py`, `content.json`, `speaker_notes.json`, `assets/layout.pptx`, and a new `presentation/README.md`.
- Updated `SLIDES_OUTLINE.md` and `presentation/REHEARSAL.md` to the 12-slide deck.
- Audit: found that the code uses `np.trapezoid`, which needs NumPy 2, and changed `requirements.txt` to `numpy>=2.0`. Added input checks to `src/eig.py` and `src/finite_sample.py`, and a test file `tests/test_extended_checks.py`.
- Reported that six saved-result and proof audit scripts passed in an isolated copy. It stopped before writing its own log entry or a verification receipt.

## What Claude checked afterwards (no experiments run, no deck rebuild)

- The final deck `presentation/output/Q01_Final_Project.pptx` is unchanged: same size and time as before the cleanup, 12 slides.
- `speaker_notes.json` matches the notes in the final deck. `content.json` records the hash of the final deck.
- All 13 unit tests pass with the changed `src` files (NumPy 2.5 in the cloud workspace).
- `presentation/figures.py` runs with ordinary Python and writes 13 files; the Exp 20 chart values are 97.5, 100, 111.3, 158.4, 222.0.
- Fixed two stale references: the root README pointed to a file that was moved, and `presentation/README.md` listed a `verification.json` that does not exist.

## Not checked

- Codex's `presentation/build.py` needs the Codex runtime, so Claude could not run a full rebuild. The final PowerPoint does not depend on it.
- The changed `src` files were not rerun against the saved experiment results by Claude. The changes are input validation only; Codex reported its audit scripts passed.
- No person has reviewed the proofs. The Dec 3 team call was for coordination.

## Later: separator dots removed from the deck (Claude)

Ben asked for no dots in the slides. Edited `presentation/output/Q01_Final_Project.pptx` directly (text only):
- Title slide byline is now two lines: "Shangqing Wei, Jiawei Zheng, Benjamin Zhao" and "Data Mining, Research Question Q01".
- Footer on slides 2 to 12 is now "Data Mining Q01: Wei, Zheng, Zhao".
- The dotted rule under the Rutgers logo is part of the template and was kept.
Then ran `python presentation/build.py --capture` so `assets/layout.pptx`, `content.json` and `speaker_notes.json` match the edited deck. Checked slides 1 and 2 in a LibreOffice render.
