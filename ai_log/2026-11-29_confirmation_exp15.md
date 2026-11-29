# AI session - 2026-11-29 (midday) - Ben (with Claude; plan shaped by Codex's review)

**Goal:** the single independent confirmation of Exp 14 for Q01 part (ii).

**Plan:** `research/q01_confirmation_plan_exp15.md`, git-committed and pushed (68e67a3)
before any Exp 15 data existed. Same rule, models, budgets, sampler (N2 = 10) and comparators
as Exp 14; new seed 20261201; pre-chosen analysis: confirmed only if the rule's mean gain is
positive against all four fixed radii, each one-sided at 5% (min z > 1.645).

**Result (one run, 4 minutes, nothing changed afterwards):**
- vs zero radius: gain +0.000053 nats, z = +5.29
- vs fixed 0.01:  gain +0.000008 nats, z = +0.91 (p = 0.18)
- vs fixed 0.05:  gain +0.000095 nats, z = +6.04
- vs fixed 0.2:   gain +0.000663 nats, z = +27.3
**Verdict: NOT CONFIRMED.** The rule did not show a gain over the small fixed radius 0.01.

**What replicated across Exp 14 and Exp 15 (two independent runs):** a small gain over zero
radius, and gains over the fixed radii 0.05 and 0.2, on average over the nine cells.
**What did not:** an advantage over fixed 0.01. In Exp 14 it was +0.000020 (borderline);
here +0.000008. A small fixed radius does about as well as the adaptive rule on this class.

**Conclusion:** Q01 part (ii) is not established. Per the plan, no further runs.
Honest summary for the talk: "a small positive radius helps a little on this class, but our
adaptive rule is not better than simply fixing a small radius."

## Addendum: duplicate execution (same day)

- Codex also executed the frozen plan (experiments/15_independent_confirmation.py), finishing at 16:13 UTC. My script finished about one minute later. Neither assistant knew of the other.
- Both used seed 20261201 and the unchanged Exp 14 sampling code. So this is one dataset computed twice, not two draws. The printed results agree to all reported digits (results/15_run_output.txt and my summary CSV).
- My CSVs were written last under the same file names and replaced Codex's. The manifest now records the hashes of the files on disk, keeps the hashes of the replaced files, and explains this (field second_execution).
- I changed research/verify_exp15.py only to read my column names (one_sided_z, bonf95_lo, bonf95_hi). I ran it on the saved files, with no new simulation. All checks pass; output is results/15_verification.json. Verdict unchanged: NOT CONFIRMED.
- Lesson: when two assistants work in one repository, only one should execute a pre-registered run, and output names should include the executor.
