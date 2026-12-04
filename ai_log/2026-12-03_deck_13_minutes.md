# Deck cut to 10 slides for the 13-minute slot (December 3, 2026)

Assistant: Claude. Request from Ben after the "Final Presentation Arrangement" announcement
(13 minutes of talk, 3 of questions; six points to cover; file name 08_Wei_Q01).

## Changes

- 12 slides to 10. Removed the Exp 15 table slide and the drug-model chart slide.
  Exp 15 is now one line on the new "Two obstacles" slide (z = 0.91, needed 1.645).
  The drug-model result is one line on the last slide and in its notes.
- Order now follows the six points: question and gap, background, challenge, obstacles,
  approach (idea, Proposition 13, Exp 20), working with AI, status.
- Slide 2 states the gap: the paper leaves the choice of epsilon as future work.
- The AI slide gives three corrections from the logs: bias formula 0.500 against exact 0.841;
  predicted gain at N = 60 that did not appear (claim moved to N of 240 or more);
  score bound that was not valid in all cases (now R = log 1576).
- Speaker notes rewritten to about 12 minutes 35 seconds. Proposed split: Ben 1-2 and 9-10,
  Garvey 3-5, Will 6-8. The team has not agreed to this split.
- No numbers changed. The Exp 20 table and chart are the same.

## Checks and limits

- Edited the PowerPoint with python-pptx, rendered all 10 slides in LibreOffice and looked at them.
  Not checked in native PowerPoint.
- Ran `python presentation/build.py --capture` (now expects 10 slides).
- Edited `build.mjs` by hand for the new slide numbers (images, Exp 20 table on slide 8,
  Exp 15 table removed). I could not run it: it needs the Codex runtime. Run
  `python presentation/build.py --check` there before a rebuild.
- No experiment or proof work in this session.

## Rename

- At Ben's request the deck is now `presentation/output/08_Wei_Q01.pptx`, the name the course requires.
  A PDF copy `08_Wei_Q01.pdf` is next to it (LibreOffice export of the same file).
- Active files and build scripts use the new name. Older logs and the archive keep the old name as history.
