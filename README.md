# Calibrating the KL Radius in Robust Expected Information Gain

Data Mining (16:960:588), Rutgers, Fall 2026 - final project, research question Q01.

Based on: Go, J. and Isaac, T. (2022). *Robust Expected Information Gain for Optimal
Bayesian Experimental Design Using Ambiguity Sets.* UAI 2022. [PMLR proceedings](https://proceedings.mlr.press/v180/go22a.html).

## Question
Expected information gain (EIG) ranks experiments, but it depends on the prior.
Go & Isaac define robust EIG (REIG): the minimum, over all priors q with
KL(q || p) <= eps, of an **affine (tangent) approximation** of EIG (their eq. 11, 14).
This is not the same as the true worst-case EIG over the ball (their eq. 9), but
they show EIG >= REIG >= true worst case, and the gap to the true worst case is at most eps.

How should the radius `eps` be chosen? Too small gives little protection against a
wrong prior or a noisy estimator; too large makes the design overly cautious.
The paper leaves this open (Sec. 8).

## Assigned Q01 target and current status

Q01 asks for a radius chosen using nominal simulations with (i) nominal-design
consistency and (ii) a regime of benefit over zero and prespecified fixed radii
at equal TOTAL model-likelihood evaluations, including tuning and validation.
Exact EIG may be used for external assessment, not tuning.

- **Conditional progress on (i):** blog Proposition 8 proves a finite-design regret
  bound for the implemented capped common-radius rule under bounded positive
  likelihoods, finite outcomes, joint increasing N/M and controlled optimizer error.
- **Restricted evidence on (ii):** Exp 12--15 did not establish the full gain on their first class.
  Exp 19 supports benefit on a constructed local family. Exp 20 tests one fixed mixture
  at two budgets with exact realized-channel EIG assessment; see blog Section 5.11 and
  `results/20_fixed_class/confirmation.json`. Reference-protocol likelihood costs are
  distinguished from cached implementation calls. This is a restricted solution candidate,
  with numerical-tolerance and expert-review qualifications, not a general solution.
- **Same-rule proof:** Proposition 13 covers the tested capped plug-in formula with exact
  evidence. `src/radius_rules.py` supplies the previously missing degenerate-data fallback
  and a tolerance-controlled selector; this is distinct from the frozen experiment kernel.
- **Separate side result:** Proposition 7 gives finite-sample containment for a
  Gaussian prior fitted from real parameter observations. It does not answer the
  nominal-simulation core. Proposition 6 does not prove that core impossible.

## Broader-use follow-up (exploratory)

Exp 21--23 distinguish robustification from useful calibration. Random-model transfer
mostly failed; a bounded-score validation guard defaulted to zero. The paper's
pharmacokinetic application showed larger gains over zero, but fixed radii beat
the adaptive rules. See blog Section 5.12 and `research/q01_broader_use_findings.md`.
These are not new confirmation claims or general guarantees. The application uses
plain NMC, independent quadrature assessment, and counted likelihood evaluations.

## Layout
```
src/eig.py            EIG / REIG estimators, closed forms for the linear-Gaussian model
src/binary_tests.py   the paper's two-blood-test example, computed exactly
src/sensors.py        sharp-vs-broad sensor model where the robust design choice flips
experiments/          one script per experiment, fixed seeds
results/              CSVs and figures written by the experiments
ai_log/               one note per AI session: prompt, output, how we checked it
docs/                 the blog (GitHub Pages)
```

## Experiments
| Script | Question |
|---|---|
| `00_baseline_linear_gaussian.py` | Does sampled REIG (Algorithm 1) match the exact closed form? |
| `01_inner_noise.py` | How does inner-estimator noise (N2, M) bias sampled REIG at each eps? |
| `02_bounds_check.py` | Do the paper's bounds hold, and how far is REIG from a worst-case prior? |
| `03_two_tests.py` | The paper's two-test example: REIG vs true worst case as eps grows |
| `04_eps_calibration.py` | Exploratory rule: choose eps where REIG of an upper-bound estimator meets REIG-max of a lower-bound estimator |
| `05_competing_designs.py` | Sharp vs broad sensor: where does the robust choice flip, and does REIG agree with the real worst case? |
| `06_noisy_design_choice.py` | With noisy EIG estimates, which method picks the nominal-best sensor most often? |
| `07_calibrated_radius.py` | Does eps = z^2/(2N) make REIG a calibrated confidence bound, and does the PCE/NMC interval approach its target coverage for fixed M as N grows? (~8 min) |
| `08_paired_certified_choice.py` | Certified design choice from a paired, calibrated lower bound on the EIG difference (~1 min) |
| `09_theory_checks.py` | Theorem 4 (prior fitted from data, eps_p = chi2_k/(2 n0)) and Proposition 5 (delta-method bound) (~7 min) |
| `10_symbolic_check.py` | Symbolic (sympy) derivation of the expansion behind Theorem 1, incl. the 2nd-order term (seconds; needs `pip install sympy`) |
| `11_finite_sample_prior.py` | Finite-sample Gaussian prior-containment radii and a misspecification negative control |
| `12_equal_work_selection.py` | Fresh-seed equal-likelihood-work nominal-regret comparison, including all failed comparisons |
| `13_sign_prediction.py` | Follow-up diagnostics, true-versus-noisy spread, adjusted paired comparator gains |

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
for f in experiments/[0-9][0-9]_*.py; do python "$f"; done
```

## Notes on the estimators
- `d_samples_nmc` shares one set of M prior samples across all outcomes when
  estimating p(y). This is valid but makes errors in different d_i correlated.
- "Exact" REIG in the experiments uses a closed form for the Gaussian model,
  so it has no Monte Carlo error at all.

## Team workflow
- Work on a branch, merge through a pull request.
- Fix random seeds; note the exact command that made each figure.
- Log every AI session in `ai_log/` (copy `ai_log/TEMPLATE.md`).

## Finite-sample Gaussian prior extension (Nov 28)

Run `python experiments/11_finite_sample_prior.py` for a finite-sample alternative
to the asymptotic prior-fit radius. `src/finite_sample.py` provides a conservative
deterministic radius and an exact-marginal Monte Carlo rank radius. Both require
real iid observations from a correctly specified univariate Gaussian prior.
The local blog's Proposition 7 gives the proof and distinguishes KL-containment
coverage from EIG-bound coverage. A uniform-prior negative control demonstrates
failure under misspecification. This does not solve general radius selection.

## What the project establishes

- Sampling calibration: asymptotic coverage for nominal EIG, given iid terms,
  suitable moments, and fixed inner budgets. This is not a finite-sample guarantee.
- Gaussian prior fitting: finite-sample KL containment from real iid observations
  of the parameter population when the Gaussian family is correct. Rank-radius
  coverage averages over data and calibration randomness; the deterministic
  alternative is conservative.
- Containment transfers to a simultaneous population EIG lower bound. Numerical
  REIG approximation error is separate, and a statistically valid bound may be zero.
- The crossing rule and combined-radius formula remain exploratory/heuristic.
  General prior misspecification, reliable equal-work benefit, optimal design-regret
  calibration, and novelty are not resolved by these results. See the blog's scope table and Proposition 7.

## Presentation and verification

The active deck is the 10-slide Rutgers version. See `presentation/README.md`
for the one build workflow. Earlier deck scripts are kept in `presentation/archive/2026-12-03/`.


- `presentation/output/Q01_Final_Project.pptx`: Rutgers-themed deck with 10 slides
  total, including the final reference slide, and no backup slides. Authors: Shangqing Wei,
  Jiawei Zheng, Benjamin Zhao. Contributions are described as joint discussion.
- `presentation/REHEARSAL.md`: timing, likely questions, and the research status.
- `SLIDES_OUTLINE.md`: synchronized outline.
- Run `python -m unittest discover -s tests -v` for independent primal/dual,
  exact-control, likelihood-budget and calibration checks.
- `research/q01_confirmation_plan.json` freezes the Exp 12 comparison. All 36
  exploratory pilots are in `results/pilot/12_channel_search.json`.
- `results/12_equal_work_metadata.json` records budget accounting and limits.
  `results/environment_2026-11-28.json` records package versions.

The late-course announcement sets presentation Dec 7 and blog submission Dec 11,
2026. The final handoff does not automatically commit, push, or submit anything.

Exp 13 adds tiny adjusted gains over zero in two tested neighboring models, but
no established joint advantage over the declared zero and fixed comparators.
No detected significant loss is not a safety guarantee. Reproduce the Exp 12 tie
analysis with `python research/diagnose_exp12_tie.py`.
