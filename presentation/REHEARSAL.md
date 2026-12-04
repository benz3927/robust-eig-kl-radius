# Rehearsal for the current Rutgers deck

12 slides total, including references. Aim for approximately16 minutes inside the
15–20 minute slot. Use `output/Q01_Final_Project.pptx`; older decks/builds are archived.

## Current flow

| Slides | Topic | Notes currently name |
|---|---|---|
| 1–4 | Title, question, background, AI process | Ben |
| 5–7 | Failed test, counterexample, why a penalty can help | Garvey |
| 8–11 | Conditional consistency, Exp20, application, conclusion | Will |
| 12 | References/questions | Ben |

The team reported that roles were assigned and everyone would read before a joint
meeting Sunday December6 at3pm. Check the named split against that agreement;
this document does not invent proof review or approval.

## Explain these without reading the notes

- **p and q:** priors over the SAME unknown parameter theta, not training/test data.
- **y and xi:** simulated outcome and candidate experiment, respectively.
- **KL/epsilon:** directional prior divergence and its allowed radius; the drawing
  is schematic. The criterion uses fixed information scores under the reference p.
- **EIG vs REIG:** nominal average learning versus the worst affine score in a KL ball.
- **Consistency vs benefit:** eventual nominal quality versus a finite-budget gain.
- **Regret:** best nominal EIG minus the EIG of the chosen design.
- **Counterexample:** forbids strict improvement everywhere, not Q01's existential
  benefit requirement. Use the same tie rule for both selectors.
- **Prop13:** exact evidence, independent bounded unbiased outer terms, finite K,
  and vanishing numerical errors. It does not automatically cover biased PK NMC.
- **Exp20:** small positive mean gain on one fixed mixture, averaged over two budgets;
  some individual settings lose. Work uses a reference-oracle charge equivalent to
  the cached scores. Exact enumeration is cheap on this tiny model.
- **PK:** simulation of a published drug model, not patient data. A radius helps
  over zero, but fixed radii beat adaptive calibration. Plain NMC, not VNMC/ACE.
- **Radius:** the tested plug-in may choose below1/(2N); it is not always the schedule.

## Before Monday

1. Run the full talk together with a timer and agreed handoffs.
2. Open the deck in native PowerPoint and check bullets, formulas, figures and notes.
3. Read Props12/13 and the corrected Theorem11 sketch; record specific checks and
   unresolved concerns rather than declaring every proof verified.
4. Confirm that the blog's shared “we” reflection accurately describes everyone's work.
5. Decide who answers proof, numerical and experiment questions by actual understanding.

The complete research record remains in docs/full.html. Don't narrate all23
experiments during the presentation. The slides intentionally focus on the main story.
