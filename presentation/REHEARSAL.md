# Rehearsal for the current Rutgers deck

10 slides total. The slot is 16 minutes: about 13 minutes of talk and 3 of questions
(Monday Dec 7, 8:12–8:28 PM, team 8). The note targets total about 12 minutes 25 seconds. The spoken script contains about 1,720 words, excluding speaker labels, pointing cues and Sources. At 135 words per minute that is about 12.7 minutes (13.8 at 125) before pauses. This is an estimate, not a timed rehearsal. Rehearse together and keep the talk within 13 minutes.
Upload `output/08_Wei_Q01.pptx` (one file per team) to the course Google Drive folder by Sunday Dec 6, 11:59 PM.
`output/08_Wei_Q01.pdf` is a PDF copy of the same 10 slides, made from checked slide renders to preserve the fonts (a static image-based copy). Use `output/08_Wei_Q01.pptx`; older decks/builds are archived.

## Current flow

| Slides | Topic | Notes currently name |
|---|---|---|
| 1–4 | Part 1: title, the question, background, the challenge and the gap in the paper | Ben |
| 5–7 | Part 2: our approach (why a small radius can help). Part 3: consistency (Proposition 13), main test (Exp 20) | Garvey |
| 8–10 | Part 3: two obstacles (Exp 15, Proposition 12), status and next steps, working with AI (last slide) | Will |

There is no separate reference slide; the blog and code links are on slide 9. The drug-model (PK) result has no slide; it is one line on slide 9 and in its notes.

The split above is the one Ben chose on Dec 3 (targets: about 4:35 Ben, 3:55 Garvey, 3:55 Will); each person speaks once.
The team reported that roles were assigned and everyone would read before a joint
meeting Sunday December 6 at 3 pm. Check the named split against that agreement;
this document does not invent proof review or approval.

## Explain these without reading the notes

- **p and q:** priors over the SAME unknown parameter theta, not training/test data.
- **y and xi:** simulated outcome and candidate experiment, respectively.
- **KL/epsilon:** disagreement between priors and the allowed limit; the drawing
  is schematic. The criterion uses fixed information scores under the reference p.
- **EIG vs REIG:** average learning under p versus the lowest approximate score over allowed priors.
- **Consistency vs benefit:** approaching the best choice with more samples versus helping at a limited budget.
- **Regret:** best nominal EIG minus the EIG of the chosen design.
- **Counterexample:** rules out a strict gain everywhere. Q01 asks for a gain on a stated family. Use the same tie rule for both selectors.
- **Prop13:** exact evidence, independent bounded unbiased outer terms, finite K,
  and vanishing numerical errors. It does not automatically cover biased PK NMC.
- **Exp20:** small positive mean gain on one fixed mixture, averaged over two budgets;
  some individual settings lose. Work uses a stated likelihood-evaluation protocol. The code stores tables to avoid repeated calls. Exact enumeration is cheap on this tiny model.
- **PK:** simulation of a published drug model, not patient data. A radius helps
  over zero, but fixed radii beat adaptive calibration. Plain NMC, not VNMC/ACE.
- **Radius:** the tested plug-in may choose below 1/(2N); it is not always the schedule.

## Before Monday

1. Run the full talk together with a timer and agreed handoffs.
2. Open the deck in native PowerPoint and check bullets, formulas, figures and notes.
3. Read Props12/13 and the corrected Theorem11 sketch; record specific checks and
   unresolved concerns rather than declaring every proof verified.
4. Confirm that the blog's shared “we” reflection accurately describes everyone's work.
5. Decide who answers proof, numerical and experiment questions by actual understanding.

The complete research record remains in docs/full.html. Don't narrate all 23
experiments during the presentation. The slides intentionally focus on the main story.

## Reading the speaker notes

Each slide begins with the speaker name and a target time. Those are preparation labels. The following short paragraphs form the spoken script, including figure explanations and transitions. The separate Sources section is for checking references and answering questions, not for reading aloud. The script defines its terms without requiring the blog. Keep Ben 1–4, Garvey 5–7 and Will 8–10.
