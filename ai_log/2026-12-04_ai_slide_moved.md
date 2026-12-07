# Dec 4, 6:40 PM: AI slide moved after the obstacles

Ben noticed that Hu's Dec 3 list ends with obstacles and then working with AI, and that AI in the middle of the deck had nothing to connect to. New order: 5 approach, 6 consistency (Prop 13), 7 main test (Exp 20), 8 obstacles, 9 working with AI, 10 status.

- Speaker split: Ben 1-4, Garvey 5-7 (approach, consistency, main test), Will 8-10 (obstacles, AI, status). Targets unchanged: about 4:35 / 3:55 / 3:55.
- Notes: hand-offs rewritten for slides 5-9; slide 1 roadmap and slide 4 closing line updated; slide 9 label now "Part 3: Working with AI".
- build.mjs image map and native-table slide number updated (6 m_bound, 7 f_exp20, 8 f_ab and m_ab; table on slide 7). build.mjs was not run.
- build.py --capture run. The PDF was re-exported from the pptx with LibreOffice (text can be selected; fonts may differ slightly from Codex image copy). Upload the pptx, or a PDF exported from PowerPoint.

## Update, 6:55 PM: AI is now the last slide

Ben and his dad (Max) wanted AI last, so it reads as a clear account of how we worked and does not pull attention from the results. It also matches the order of Hu's Dec 3 list. Final order: 8 obstacles, 9 status, 10 working with AI. Will speaks 8-10.
- The "AI lesson" bullet was removed from the status slide (slide 9) because slide 10 says it. Blog and code links stay on slide 9.
- Slide 9 notes now end "Last, here is how we used AI along the way." Slide 10 notes open "Last, how we used AI." and end with the thanks and the call for questions.
- Slide 1 roadmap: "results, the obstacles we hit, where things stand, and finally how we used AI."
- build.py --capture run; PDF re-exported with LibreOffice.

- 6:58 PM: toned down the last line of slide 10 ("Did not help: overconfident answers, and one test run twice. Two AIs agreeing was not enough on its own.") and the matching sentence in its notes. PDF re-exported.

- 7:30 PM: slide 10 last line now "Did not help: answers that sounded general but held only in some cases. We checked what each result actually proved." Notes: the closing paragraph says results were right in some cases but sounded general, so we read each for what it proved. "One test run twice" stays in the notes. PDF re-exported.

- 7:35 PM: slide 10 last line final: "Did not help: special-case answers presented as general ones. We read closely to see what actually held." Notes add the "for all" versus "for some cases" framing (Ben). PDF re-exported.

- 7:40 PM: slide 10 last line: "Did not help: special-case answers that sounded general. We read closely to see what actually held." The AI often labelled results as model-level or exploratory (see ai_log winners_curse), so the notes now say it often said so but the answers still sounded general, and the reading was on us.

- 7:55 PM: added "Why it matters" to slide 2 (slide bullet and Ben's notes), because Hu's Nov 14 list asks why the problem is interesting. Slide 10 notes now name the loop (propose, check against the paper or a known answer, second assistant reviews, failures go back for a fix and are checked again) and were trimmed. Whole-deck check against the Nov 14 and Dec 3 lists: every question is on a slide or in the notes. Spoken length is about 1,720 words (Ben 634, Garvey 523, Will 564), about 12.7 min at 135 wpm and 13.8 at 125; trim slide 7 and 8 notes first if the timed run is long.

## 8:55 PM: build sources fixed after Codex review of 8f2a13a
- build.mjs: Exp 20 table now fills slide 7 (was slide 8).
- build.py capture: notes are now read through each slide's own relationship, not by notesSlide file number. This was why speaker_notes.json kept the old order.
- speaker_notes.json recaptured in final order (10 = AI). Full rebuild not run (needs Codex runtime).

## 2026-12-06 4:30 PM: slide 5 picture is now a real simulation
- Ben asked for a real (simulated) picture instead of a sketch, so the audience can see why a lucky score matters.
- presentation/figure_lucky_real.py: 8 equally good experiments from the Exp 20 class (experiments/local_class_18.py), N = 240, 20,000 runs, seed 20261206. Share of runs with the top estimated score: 6.9, 8.7, 8.7, 11.1, 11.0, 14.3, 19.8, 19.5 percent (fair share 12.5). Script reproduces the saved png exactly.
- Garvey's slide 5 notes rewritten to describe this chart. figures.py now calls the script. New exploratory simulation, not part of the pre-specified Exp 20. Slides 3 and 8 pictures are still labelled illustrations.
- pptx and pdf re-exported (LibreOffice render checked, not native PowerPoint).

- 4:20 PM: per Ben, the sketch is kept below the simulated chart on slide 5 (chart on top). Notes point to both. Simulated score estimates are close to normal (skew at most 0.2, excess kurtosis under 0.1), but not exactly normal.

- 4:30 PM: slide 5 charts made larger and clearer (bigger fonts, x labels name the questions "1-4 or 5-8?" and "is it 1?", title states theta uniform on 8 states). Sketch redrawn larger as figures/f_lucky_sketch.png. Slide 7 bullet now says the 72,000 problems are like slide 5 but with true gaps drawn from a normal curve. Note for Codex: build.mjs does not yet place f_lucky_sketch.png on slide 5, so a full rebuild would drop it.

- 4:35 PM: slide 5 chart now shows a small grid under each bar with how that experiment bins the 8 states (same color = same answer, striped = random answer). Garvey notes say the noise was added so all eight are equally good.

- 4:40 PM: slide 5 chart simplified per Ben: grids removed, title "8 experiments, all truly equal. Which one has the top estimated score?", y axis "% of runs it is picked", ends labeled steady "1-4 or 5-8?" and noisy "is it 1?", gray-to-red bars. Garvey notes rewritten to match.

- 4:45 PM: slide 5 chart labels made plain (steady score: splits the states in half; noisy score: singles out one state), values inside bars, more space.

## 2026-12-06 5:20 PM: slides 1-7 notes tightened; slide 2 gets a real drug-model figure
- Ben asked for clearer, more concise slides and notes for Ben (1-4) and Garvey (5-7), with a visual of the experiment.
- New presentation/figure_pk_example.py -> figures/f_pk_example.png: top, 40 patients drawn from the Go-Isaac prior (drug level over 24 h); bottom, reference13 EIG of the 12 blood-draw times from results/22_pharmacokinetic_transfer/summary.json. Best time is 16 h (1.198 nats). Numerical reference, no rigorous error bound.
- Slide 2 bullets shortened (21 pt), "Our goal" bullet dropped (slide 4 states the goals). Notes for slides 1-7 rewritten shorter with the same facts; slides 1-4 notes got Target and Sources lines back. Spoken words: Ben about 460, Garvey about 435.
- Not done: build.mjs does not place f_pk_example.png on slide 2.

- 5:30 PM: slide 5 sketch replaced by real data: figures/f_lucky_spread.png, histograms of the estimated EIG over the same 20,000 runs for the steadiest and the noisiest experiment (true EIG 0.12 for both; sd 0.0092 vs 0.0184; share of runs above 0.14: 1.4% vs 13.7%). Both slide 5 charts now come from the simulation. Charts enlarged. Garvey notes updated.
- 5:35 PM: slide 5 wording: "score (estimated EIG)" in the first bullet and the bar chart title.
- 5:40 PM: distributions stated on the figures. Slide 2: prior p log(ka,ke,V) ~ N(mu, 0.05 I), ka>ke; y ~ N(c(t), 0.01c^2+0.1). Slide 5: p is Uniform{1..8}. More space between the slide 5 charts. Slide 2 sources explain mu.
- 5:45 PM: Ben found "score" vague. Slides 1-4 text and notes now say EIG, robust EIG, or EIG estimate instead of "score" (slide 3 title: "EIG and robust EIG"; slide 1 notes: "pick the experiment that maximizes EIG").
- 5:55 PM: full clarity pass. Slide 3: EIG bullet defines d(theta, xi). Slide 6: "scores" -> per-sample values d; R is the range of d; numerical error = solver and rounding. Slide 7: "same simulation budget". Slide 9: "estimate errors". Garvey slide 5 notes explain lambda-hat (larger when noise differs between experiments relative to the real gaps; zero when all equally noisy; from src/radius_rules.py). Will slide 8 notes define d-bar.
- 6:00 PM: slide 5 bottom chart uncrowded (legend left, true-EIG label right of the line), gap above footer.
- 6:15 PM: formulas made explicit. Slide 3 adds d(theta,xi) = KL(p(y|theta,xi) || p(y|xi)) = integral of p(y|theta,xi) log ratio dy (figures/m_d.png). Slide 4 adds "In practice: I-hat_N = mean of d-hat over N draws theta_i ~ p; xi-hat_N = argmax of I-hat_{N,eps}" (figures/m_est.png), so it is clear why estimates are noisy and where eps enters. Notes updated for both. Formula pngs made with matplotlib mathtext, not in build.mjs.
- 6:20 PM: slide 1 notes open with a general idea of choosing an experiment; slide 2 notes explain the drug example in more depth (three numbers, prior typical values, 12 sampling times, bars = EIG per time, best 16 h, 2-4 h near the peak lowest per reference13).
- 6:25 PM: slide 1 notes shortened to about 35 seconds (80 words).
- 6:35 PM: Ben had Gemini review the notes. Applied the valid points: slide 3 notes theta = three numbers incl. volume; slide 4 formula E[...] and 0.01 decimals (figures/m_ben.png) and notes explain c; leftover "score" wording on slides 5 and 8 (text and notes) and slide 9 notes; slide 10 notes align the proof-range correction with the slide. Rejected: table "run together" (PDF extraction artifact), "16 h wins because lines spread" (not supported once noise is counted), Gemini timing arithmetic.
- 6:40 PM: title "Choosing the KL radius" (was "Calibrating"). Blog (docs/index.html): subtitle and page title match; Updated Dec 6; slide 2 drug-model figure added to "Start here"; the two slide 5 simulation figures added to 4.3 (labelled exploratory); one-line "In short" summaries at the top of 4.4, 4.5 and 4.6. Review-status line kept as is (not yet reviewed by a person).
- 6:45 PM: blog title now matches the talk: "Choosing the KL Radius" / "Robust expected information gain: when does the radius help?" (index.html and full.html).
- 6:55 PM: slide 2 and blog figure title now say "k_a, k_e, V each log-normal, independent, k_a > k_e" instead of the vector form.
- 7:00 PM: full check with Fable. Numbers on slides 2, 5, 7, 8, 9 re-verified against saved results. Fixed: slide 5 notes described lambda-hat wrongly (it grows with estimate noise relative to the real gaps; zero when all equally noisy); slide 8 picture and formula no longer say "score" (I-hat_eps(A) <= d-bar_A); slide 5 bullet wording; slide 2 notes peak time and reference13 explained.
- 7:10 PM: slide 2 and blog figure now name the variables: k_a = absorption rate, k_e = elimination rate, V = volume.
- 7:15 PM: per Ben, slide 2 and blog figure title simplified: "Each line is one patient drawn from our prior p (40 shown). Measured level: y ~ N(c(t), 0.01c(t)^2+0.1), with c(t) the patient curve". k_a, k_e, V stay in the notes and blog caption only.
- 7:20 PM: true vs estimated EIG made explicit. Slide 2 bottom chart title: "True EIG of each sampling time (average over all possible patients)"; slide 2 and 4 notes say the estimate uses only N simulated patients, so it is noisy.
- 7:35 PM: slide 8 sketch replaced by a real simulation of the exact Proposition 12 example (presentation/figure_prop12_real.py, uses src/q01_selection.robust_mean_batch; seed 20261206, N = 10, 20,000 runs). Share of runs that pick the truly better A: radius 0: 93.8% (exact 93.6%), 0.01: 93.8%, 0.05: 79.1%, 0.2: 30.7%. Will notes and sources updated. Exploratory, made for the talk. Only the slide 3 circle is still a sketch.
- 7:45 PM: settings stated on each results visual. Slide 8 chart title gives the prior (theta uniform on 8 states), two experiments, exact outcome probabilities, N = 10, 20,000 runs. Slide 7 bullet: "72,000 problems like slide 5: theta uniform on 8 states, 8 experiments, normal true gaps."
- 8:00 PM: Ben saw the new formula images on slides 3 and 4 look fuzzy in PowerPoint. Re-rendered m_d, m_est, m_ben at 500 dpi (were 200); small space added after the integral sign.
- 8:05 PM: all formula images (m_eig, m_reig, m_d, m_est, m_cons, m_ben, m_rule, m_bound, m_ab) re-rendered at 500 dpi and the charts made for the talk (slide 2, 3 circle, 5, 8) at 400 dpi; same content and positions. Effective resolution on the slides is now about 380-710 dpi (was about 185-290). Slide 7 chart unchanged (242 dpi). Scripts updated to the new dpi.
- 8:20 PM: final readability pass. Slide 8 now says what A and B are ("6, 7, 8, or 1-5?" vs "1-4, or 5-8?"); Will notes explain them and are shorter. Long note paragraphs split on slides 3, 4, 5; lambda-hat sentence simplified; slide 10 loop sentence split. Targets reset from word counts at 135 wpm: about 1,660 spoken words, 12.3 minutes (Ben 4:30, Garvey 3:15, Will 4:35).
- 8:15 PM: Ben asked for two clean copies in presentation/output: 08_Wei_Q01.pptx WITHOUT speaker notes (for the upload) and Notes.pptx WITH notes (for the team). Same slides in both. Warning for Codex: do not run build.py --capture on the no-notes file, it would blank speaker_notes.json; capture from Notes.pptx instead. speaker_notes.json currently holds the final notes.

- 8:35 PM Dec 6 (Claude): body text on all slides changed to simple dash bullets (no hanging indent without a bullet); slide 8 A/B are indented dash sub-bullets; slide 9 links line unchanged. Slightly tighter paragraph spacing on slides 4 and 7 so the last line clears the footer. Applied to 08_Wei_Q01.pptx (no notes), Notes.pptx (with notes) and the PDF. Checked in LibreOffice only. build.mjs not updated.

- 8:50 AM Dec 7 (Claude): blog review line changed from "not yet reviewed by a person" to "read through by our team, but no expert has reviewed the results or the proofs" (docs/index.html, docs/full.html). Index date set to Dec 7. Expert-review caveats elsewhere unchanged.
- 9:05 AM Dec 7 (Claude): docs/index.html summary table now says "about 25-27% (Exp 22)" instead of "21-27%", to match the Exp 22 table (26.9% and 25.1%). The 21% came from the Exp 23 rerun, which the blog does not show for the plug-in rule.
- 9:25 AM Dec 7 (Claude): final-version pass on the blog. index.html: "Draft" label removed; the Exp 20 family is described concretely (overview, summary table, Section 4.5, conclusion); plug-in formula for lambda-hat written out in 4.4 (from src/radius_rules.py); N and M stated explicitly for Exp 22; road map and "In short" lines added for 4.1-4.3; headings matched to the contents list; glossary entry for class/family; proof of Prop 13 uses b (not p) for the penalty. full.html: "Draft" changed to "History"; Exp 12 caption now gives the three (N, M) pairs and costs. Checks: all 640 math expressions parse in MathJax, no broken anchors or images, Prop 12 and Prop 13 proofs re-derived by hand. full.html was checked for consistency, not line-edited.
- 9:40 AM Dec 7 (Claude): added "All experiments at a glance" table (Exp 0-23: question, setting, outcome) to Section 6 of docs/index.html, built from docs/full.html and results/. Outcomes for Exp 12-23 checked against saved results; Exp 0-11 rows summarize the findings stated in the full record.
- 10:00 AM Dec 7 (Claude): blog is now one page, to match the example blog and the Nov 14 announcement. docs/index.html = the article + new Section 1.1 (related work, from the record) + new Section 3.1 Methodology (required by the announcement; the short version had none) + collapsed appendix A3, A5, A6, A7 holding the full record (ids prefixed a-, section numbers prefixed A, review notes updated). docs/full.html is now a redirect to index.html#appendix; the old full page is in git history (commit 014d374 and earlier). Checks: 635 math expressions parse, no duplicate ids, no broken anchors, tags balanced, links into a closed section open it. Not yet checked on the live site.
- 10:15 AM Dec 7 (Claude): moved the "All experiments at a glance" table from the old Section 6 to the start of Section 4 Results; Section 6 removed, its list of appendix contents moved into the appendix intro. Article sections are now 1 to 5, then the appendix and references.
- 10:45 AM Dec 7 (Claude): applied the valid points of a DeepSeek review to docs/index.html: "selection regret" stated in the overview; dual variable in Section 2 renamed to beta (lambda is kept for our rule); note that Prop 13 covers any radius at most 1/(2N); sign convention before the Exp 20 table; absolute regret numbers for the drug model (from results/22 summary.json); two limits added (Prop 14 guard had no power; what an expert should check); union bound named; interval note in 3.1; "Is this a general method? No" row; Status column in the experiment table; appendix numbering explained. Not applied: the claim that the Prop 12 table cell overstates the proof (the proof does show the robust choice is never better than zero radius on that class), team division of labour (only the team can write it).
- 10:55 AM Dec 7 (Claude): live page checked at commit 76d2537 (beta in Section 2, Status column, new short-answer row, table at start of Section 4, math renders). Two table cells reworded so the formula no longer shows a small scrollbar; Prop 12 cell reworded to "no radius rule does better than zero radius".
