# Rutgers deck accuracy and reproducibility review (Codex)

Read the user's pasted group feedback and inspected the new12-slide Rutgers deck,
its figure generator, Python builder and notes. The user's theme and layout remain.

The Exp20 chart arithmetic was right but used copied rounded values. A reviewed
figure generator now reads the original JSON and computes the equal-cell average
zero regret and all normalized bar values directly. The original chart also
labelled plug-in results as the exact1/(2N) schedule; corrected the label in the
reviewed copy. Both the scalar cap and the data-chosen rule are distinguished.

Restored assumptions lost in simplification: exact evidence, independent bounded
unbiased outer scores, finite K and vanishing numerical error. Clarified p/q,
affine REIG, strict universal benefit and the conditional conclusion. Labelled
A/B and lucky-score sketches as illustrations. Figures and formula images remain
code-generated. No empirical results, experiments or proof arguments changed.

Another editor modified the shared generator during review, so Codex isolated its
reviewed sources and figures under new names. The PowerPoint lock file showed
an open deck; the original was not overwritten. Source edits made before this was
noticed may have been incorporated by the other editor; they are not claimed as
an independent rebuild. The delivered reviewed copy uses Artifact Tool import,
focused edits and export. The Python-PPTX builder was syntax-checked but not run.

The new validator rejected absolute package relationship targets in the source
PPTX. An unedited import/export normalized a PRIVATE reference; the supplied file
was preserved. Font and cover checks used that normalized equivalent reference.
The reviewed output passed package/layout/font checks and first-party reimport.
Every reviewed slide was rendered and inspected. Native PowerPoint was not tested.

README/rehearsal pointers distinguish the12-slide Rutgers version from the older
21-slide dark deck. Office lock files are excluded from Git. No message, commit,
or push was performed by Codex in this review.

The review was refreshed on top of the latest on-disk deck after commit b5b22d8, preserving its newer readable application figure and plain notes. Only the focused accuracy edits were reapplied. The separate reviewed copy passed validation; the original open deck was not replaced.
