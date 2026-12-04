# Presentation

**Use `output/Q01_Final_Project.pptx`.** It is the 10-slide Rutgers deck for the 13-minute slot,
with a closing status/lessons slide and no appendix. References are in the blog.

## One active workflow

| Path | Purpose |
|---|---|
| `build.py` | One build/check entry point |
| `build.mjs` | Import the layout, populate text/results/notes, validate |
| `figures.py` | Generate all diagrams, formulas and both result charts |
| `content.json` | Editable slide text and source identities |
| `speaker_notes.json` | Notes for all ten slides |
| `assets/layout.pptx` | Editable layout/content seed captured from the final deck |
| `figures/` | Generated images and Exp20 chart calculation |
| `output/Q01_Final_Project.pptx` | The one presentation to use |
| `REHEARSAL.md` | Current flow, key explanations and rehearsal checklist |
| `archive/2026-12-03/` | Earlier dark/Rutgers/review workflows, retained for history |

`assets/layout.pptx` deliberately contains the final 10-slide layout and original
text. It is not a blank university template. Keeping it allows the importer to
preserve the logo, masters, native tables, font roles and image positions.

## Build safely

From the repository root, using a Python environment with the root requirements:

    python presentation/build.py --check

This regenerates figures, builds a private copy, renders all slides and runs package,
layout/font and first-party import checks. It leaves the final deck untouched.
The last receipt and rendered slides are recorded in `.build/last_build.json`.

To replace the final deck after checking, close it in PowerPoint and run:

    python presentation/build.py

To capture intentional edits made in the final PowerPoint back into the layout,
text and notes sources, run this explicit operation before rebuilding:

    python presentation/build.py --capture

This does not rebuild slides or run experiments. Review the Git diff after capture.
For ordinary wording changes, edit `content.json` or `speaker_notes.json` directly.
Keep paragraph counts when editing content.json; layout changes belong in PowerPoint.
Scientific result tables and charts read saved Exp15/20/23 results, not copied constants.

## Runtime requirements

Figures alone use ordinary Python, NumPy and Matplotlib:

    python presentation/figures.py

PowerPoint authoring uses the Codex-bundled Node.js and `@oai/artifact-tool`, plus
its presentation validators. This workflow has been tested on this Mac; it is NOT
a promise that the private authoring runtime is available in a normal pip install.
The checked PowerPoint remains directly editable without that runtime.

The wrapper locates installed Codex defaults under the current user's home.
For another installation, set `REIG_NODE`, `REIG_NODE_MODULES`,
`REIG_RUNTIME_PYTHON` and `REIG_PRESENTATIONS_SKILL_DIR` to absolute paths.
No packages or global settings are installed/changed by the build.
No Python-PPTX authoring is used by the active workflow.

## Figure and result scope

The KL ball, noisy-score curves and A/B dots are explanatory illustrations.
KL is asymmetric; the circle is schematic. Exp20 and PK charts use saved JSON.
The PK percentage error bars scale the saved EIG-gain intervals by the observed
zero-regret mean; they are descriptive normalizations, not a separately derived
confidence interval for a ratio with uncertainty in its denominator.

A successful build checks reproducibility and file structure. It does not verify
new mathematical claims or native PowerPoint display. Rehearse in PowerPoint.
