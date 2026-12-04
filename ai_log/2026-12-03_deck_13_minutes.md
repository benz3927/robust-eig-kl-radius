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

## Reorder to the three-part announcement structure

- Ben asked for the order of the Nov 14 announcement: problem and background, methodology and AI, results and lessons.
  New order: title, question, background, challenge and gap | approach, AI | Proposition 13, Exp 20, obstacles, status.
- The gap in the paper moved from slide 2 to slide 4. Red labels now say Part 1, 2 or 3.
- Proposed split so each person speaks once: Garvey 1-4, Ben 5-6, Will 7-10. Not yet agreed by the team.
- Same content and numbers. Rendered in LibreOffice only. `build.mjs` slide numbers updated by hand, not run.
  The PDF copy was exported again from the new file.

## Speaker split set by Ben

- Ben 1-4, Garvey 5-7, Will 8-10 (about 3:50, 4:20, 4:35). Only the names in the notes changed.
  Garvey and Will have not confirmed it yet.

## Codex review applied (Dec 4)

- Slide 6: the three corrections are now in plain words. The numbers (0.500 against 0.841, N = 60, R = log 1576) stay in the speaker notes.
- Slide 9: "our first rule, based on the paper's suggestion" instead of "the paper's rule".
- Slide 6 notes: "there was no known solution to compare against".
- PROJECT_HANDOFF.md: 12 slides changed to 10.
- Rendered slides 6 and 9 in LibreOffice; PDF exported again.

## Plain-language pass (Dec 4)

- Ben asked that slides and notes be clear, not repetitive and not pretentious.
- Visible text: slide 3 (what ε limits), slide 5 (where λ̂ comes from), slide 9 ("Here a radius can never help the choice"), slide 10 (AI lesson no longer repeats slide 6).
- Notes: plainer wording on slides 3–10; removed stiff phrases and the repeated "two AIs agreeing" line. Numbers unchanged.
- Rendered in LibreOffice; PDF exported again.

## Transitions (Dec 4)

- Ben asked for smooth transitions in the speaker notes.
- Added a three-part roadmap on slide 1, a lead-in and a link to the next slide on every slide, and warm handoffs ("Thanks, Ben", "Thanks, Garvey").
- Cut about 60 words elsewhere so the script stays near 12.5 minutes (about 1,620 spoken words).
- Visible slides unchanged; numbers unchanged.

## No loose ends (Dec 4)

- Ben asked that no bullet or note leave the audience hanging.
- Slides: 5 (why the radius shrinks), 7 (regret defined in the red line), 8 (budget in plain words), 10 (plain wording for status and next step).
- Notes: defined the upper limit on regret, lambda-hat's cap, the z bar, the easy/hard mix; replaced jargon (reference algorithm, tie-breaking rule, systematic estimation error, score bound).
- About 1,690 spoken words. Numbers unchanged. PDF exported again.

## Spoken flow (Dec 4)

- Ben asked that the notes read smoothly aloud: not stiff, not choppy, not wordy.
- Rewrote the spoken paragraphs on all ten slides: joined runs of short sentences, warmer openings, plain words. Same paragraphs, content and numbers.
- About 1,720 spoken words (about 12.5 minutes). Visible slides unchanged.
- Bullets smoothed on slides 2, 4, 7, 8 and 10 (joined fragments, "family of problems" instead of "class"). PDF exported again.
- Speaker notes split into short bullets (one idea each, 1-3 sentences), as in Ben's Regression deck, with [Point to ...] cues. Same words.
- Slide 1 notes: intuitive introduction to epsilon (how far from our belief the method looks; small = trust, large = cautious; tuning like ridge).
- Slide 1 notes made concrete: EIG, prior, robust EIG, KL divergence and the KL radius named, and Q01 stated.
- Checked all notes against both announcements: slide 2 no longer repeats the intro; slide 4 says why the paper left the gap; slide 6 says AI suggested new directions; trimmed to about 1,760 spoken words; time targets updated.
