# Preserve direct slide edits and align application evidence

User supplied another assistant's direct edits to slides9 and13 and warned that
rebuilding from the source would lose them. Codex imported the edited PPTX with
Artifact Tool and preserved those changes in place; no simulation was rerun.

- Kept the lucky-noisy-leader explanation and its warning that a penalty can harm
  a genuinely better design. Synced it to presentation/build_deck.mjs.
- Slide13 had an Exp23 figure paired with an Exp22 percentage. Aligned the figure,
  caption, percentage and notes entirely to Exp23: reductions27.3366% and21.1750%,
  shown as21–27%. Exp22's separate25–27% figures in the blog remain unchanged.
- Regenerated the SAME Exp23 data as a dark, slide-sized figure with larger labels.
  Added a visible label identifying Exp23,300 paired replicates and marginal normal
  95% intervals. Caption says observed gains, not simultaneous pairwise inference.
- Synced the figure generation and layout to the tracked build source, and removed
  slide13 from the native-table requirement because it now contains a figure.
- Updated the rehearsal guide to prevent mixing the two experiments again.
- Changed slides rendered and checked at full size. Package/layout/font checks
  and first-party reimport required before replacing the current deck. Native
  PowerPoint was not tested. Old source decks and experiment results unchanged.

No commit or push was performed.
