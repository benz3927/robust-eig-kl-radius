# Proposition 14: a validation guard with a non-degradation guarantee

AI derivation, November 29, 2026. Not novelty-checked or expert-reviewed.

Fix K finite designs and N evaluated unbiased outer terms per design. Each term
lies in a common interval of length R. Terms are independent across outer indices;
correlation across designs is permitted. Fix a validation slice of n_v indices.
Let b maximize FULL-budget sample means, and let c be ANY proposed design, possibly
selected using ALL samples, including validation. For each pair k != j define
D_ki = X_ki-X_ji. Its interval length is at most 2R and mean is mu_k-mu_j.
Hoeffding and a union bound over K(K-1) ordered pairs imply, with probability
at least 1-delta, simultaneously

mu_k-mu_j >= mean_validation(X_k-X_j)
             - R sqrt(2 log(K(K-1)/delta)/n_v).

Set g=c only if the displayed lower bound for pair (c,b) is strictly positive;
otherwise set g=b. On that simultaneous event, mu_g>=mu_b pathwise. Hence

P(mu_g < mu_b) <= delta.

Because all mu lie in an interval of length at most R, also
E[mu_g-mu_b] >= -R delta. This is a conservative bound, not a positive-benefit
result. If delta=delta_N->0 and the full-budget zero selector is consistent, the
guarded selector is consistent too: its regret exceeds baseline regret only on
an event of probability at most delta_N. No extra likelihood evaluations are
required because the slice reuses existing samples; uniformity over ALL pairs
is what justifies the adaptive choice. A naive unadjusted test of a data-chosen
pair would not justify the same claim.

Important limits:
- A known valid bound R and unbiased terms are required. Biased NMC evidence needs
  bias control. Unbounded Gaussian scores require different tail assumptions.
- The margin can be much larger than relevant EIG gaps. The guard may simply
  keep zero radius on every instance: safe fallback, no gain.
- For an arbitrary proposal the fallback need not be a robust argmax. In the
  tested plug-in proposal, however, returning its radius on a switch and zero
  otherwise DOES give a scalar-radius rule with the corresponding maximizer.
  See the clarification below. It still has no demonstrated positive benefit.
- The experiment uses delta=.05 to assess finite-budget behavior. Consistency is
  the separate regime delta_N->0, e.g. delta_N=N^-2.
- Known bounds are not free information on an arbitrary simulator; the two
  bounded likelihood test families provide them analytically.

## Correction to the preliminary plan's scope statement

The generic theorem permits an arbitrary proposed design c, in which case no
single-radius representation is guaranteed. But the ACTUAL Exp 21 proposal is
an empirical robust maximizer at eps_plugin. Therefore its fallback IS a valid
scalar-radius calibration rule: return eps_plugin on a certified switch and zero
otherwise, and the selected design maximizes empirical REIG at the returned
radius. The preliminary plan's blanket statement that this implementation might
not be a robust argmax was overly cautious and incorrect. No experiment output
or selection changes as a result of this clarification. `src/guarded_radius.py`
returns that radius explicitly. Exp 21 used zero on every case because no switch
was certified. If the proposal itself is capped, the same bounded-score nominal
consistency argument also applies directly to the returned radius, even with
fixed delta; delta_N->0 is sufficient for arbitrary, possibly uncapped proposals.
