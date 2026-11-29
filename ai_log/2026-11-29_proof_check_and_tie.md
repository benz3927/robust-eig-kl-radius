# AI session - 2026-11-29 - Ben (with Claude)

**Goal:** close gaps in the Q01 work: (1) check the Prop 8 consistency proof line by line,
(2) understand why the Exp 12 equal-work test tied.

## 1. Proof check of Proposition 8 (written by Codex, checked by Claude)
Re-derived each step independently:
- Step 1 (inner error): Hoeffding on averages in [a,b], union over K*J pairs, log is
  1/a-Lipschitz. Constant (b-a)/a * sqrt(log(4KJ/delta)/(2M)) is correct.
- Step 2 (outer error): terms in [-C,C], range 2C, union over K. Constant
  C*sqrt(2 log(4K/delta)/N) is correct.
- Step 3 (radius): Pinsker gives TV <= sqrt(eps/2); a function with range 2C moves by at most
  2C*TV = C*sqrt(2 eps). Holds for any data-dependent radius under the cap. Correct.
- Step 4 (regret <= 2*eta + tau): correct.
No errors found. This is one AI checking another, not expert review.

**Caveat found:** the bound is far too loose to say anything at the tested budget. For the
Exp 12 channels (a = 0.030, b = 0.843, C = 3.35, K = 2, J = 4, N = 60, M = 5, delta = 0.05)
the right-hand side is about 50 nats, while EIG is about 0.25 nats and the gap between the
designs is 0.015. The result is a correct asymptotic statement, not a usable certificate.

## 2. Why Exp 12 tied (analysis of the saved per-run choices)
- The two designs differ by 0.015 nats; each NMC estimate has sd 0.06-0.07. The task is
  noise-dominated: even a perfect tie-break cannot move the pick rate much.
- The rule's radius is small (median 0.016; the cap 0.129 was never hit) and it changed the
  chosen design in only 4.75% of runs. In those runs it was right 53.9% of the time.
  Net effect: +0.37 percentage points.
- Unexpected: NMC's upward bias is larger for the better design (+0.056 vs +0.049), so the
  bias HELPS zero radius here. That is why the debiased "average" baseline did worse.

## 3. Exp 13: a prediction test (20,000 fresh runs per setting)
Prediction written before running: a common radius acts like mean - sqrt(2 eps)*sd, so it
should help when the better design has lower spread and hurt otherwise.
Result (gain over zero radius, z-scores): multipliers 0.96, 1.0, 1.04, 1.08, 1.12
- capped-discrepancy rule: +3.9, +3.9, -1.9, -0.8, +2.3
- fixed eps = 0.2:        -4.0, +1.5, -5.5, -10.3, -6.8
**Verdict:** the prediction was only partly right. It matches the large fixed radius when the
better design has higher spread, but the small adaptive radius still helped at 1.12, and the
large radius hurt at 0.96. So the spread penalty is not the whole mechanism (untested guess:
a small radius also reduces estimator noise, a large one adds noise).
What does hold: the rule's gains are real but tiny (at most 0.6 percentage points in pick
rate), the rule never lost significantly, a large fixed radius can lose badly, and the rule
did not beat fixed eps = 0.05 at the base model (64.6% vs 64.9%). Five z-scores were
computed without multiplicity correction; +2.3 alone is weak evidence.

**Status of Q01 part (ii):** still not established. The base model was pilot-selected, the
effect is tiny, and the rule does not beat the best fixed radius.

## Codex follow-up verification and corrections

Reproduced all 25 original Exp 13 summary rows using the same seeds. Added raw
choices, exact likelihood-budget assertions (7200), paired rule-versus-zero/fixed
comparisons, and Bonferroni normal-approximation intervals over this follow-up's
25 comparisons (20 paired rule contrasts plus five plotted fixed-.2-versus-zero contrasts). Tiny gains over zero survive at multipliers .96 and 1.0; the
positive estimate at 1.12 does not. No established loss does not imply safety.
No tested setting establishes the joint advantage over zero and the declared
fixed alternatives. Historical statements above that call gains “real” or the
rule “safe” should be read with these corrections.

Important mechanism correction: the sign prediction used TRUE conditional-score
spread. The empirical robust expansion uses NOISY estimated-score spread. At
multiplier .96, true SDs are .126/.147 but mean noisy trace SDs are .300/.282,
reversing the ordering. This is not a falsification of the expansion. The new
spread CSV records both, and the blog explains the distinction.

Added `research/diagnose_exp12_tie.py`. Its original Exp 12 traces reproduce the
saved zero-radius choices and the 4.75% / 53.9% / 0.37pp diagnostics. NMC biases
are +.0570 / +.0495, not exactly +.056 / +.049; these observations are consistent
with, rather than a causal proof of, the average baseline's poorer performance.
The Prop 8 bound is 50.14 nats at delta=.05, while the elementary regret ceiling
log(4) is only 1.386. It is a vacuous finite-sample bound here with a useful
asymptotic implication, not a statement that only exists in the limit.

All updates are local. No helper script was deleted, nothing was pushed, and
the presentation's explicitly labeled Exp 12 findings were left unchanged.
