"""Finite-sample calibration when the TRUE prior is a univariate Gaussian.

Requires n >= 2 independent observations of theta from that true prior, not
simulations from the fitted prior and not merely observations of outcomes y.
These are applications of classical Gaussian pivots / Monte Carlo ranks;
no claim of methodological novelty. EIG numerical integration error is separate.
"""
from dataclasses import dataclass
from fractions import Fraction

import numpy as np
from scipy.stats import chi2


def _validate(n, alpha):
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n < 2:
        raise ValueError("n must be an integer >= 2")
    if not 0 < alpha < 1:
        raise ValueError("alpha must lie strictly between 0 and 1")


def gaussian_kl_pivot(n, z, v):
    """KL(N(mu,sigma²) || Gaussian MLE) for Z~N(0,1), V~chi²(n-1).

    Z and V must be independent to obtain the pivotal sampling distribution.
    The MLE variance uses denominator n, not n-1.
    """
    _validate(n, 0.05)
    z, v = np.asarray(z, dtype=float), np.asarray(v, dtype=float)
    if not np.all(np.isfinite(z)) or not np.all(np.isfinite(v)) or np.any(v <= 0):
        raise ValueError("finite z and finite v > 0 are required")
    return 0.5 * (np.log(v / n) + (n + z*z) / v - 1)


def gaussian_radius_conservative(n, alpha=0.05):
    """Deterministic radius with >= 1-alpha coverage for every n >= 2.

    A union bound on Z² and the two tails of V gives an explicit radius.
    Validity is mathematical for exact quantiles; scipy introduces roundoff.
    """
    _validate(n, alpha)
    tail = alpha / 3
    u = chi2.ppf(1 - tail, 1)
    lo, hi = chi2.ppf([tail, 1-tail], n-1)
    values = gaussian_kl_pivot(n, np.sqrt(u), np.array([lo, hi]))
    return float(max(0.0, np.max(values)))


@dataclass(frozen=True)
class RankRadius:
    radius: float
    rank: int
    calibration_draws: int
    marginal_coverage: float


def gaussian_radius_rank(n, alpha=0.05, draws=999, rng=None):
    """Monte Carlo order-statistic radius with exact marginal coverage k/(B+1).

    Coverage averages over BOTH the real dataset and independent calibration
    randomness. It is NOT a conditional guarantee for one frozen calibration
    seed. Each new application should draw independent calibration randomness.
    A fixed seed is appropriate for reproducible demonstrations only.
    """
    _validate(n, alpha)
    if isinstance(draws, bool) or not isinstance(draws, (int, np.integer)) or draws < 1:
        raise ValueError("draws must be a positive integer")
    target = (1 - Fraction(str(alpha))) * (int(draws) + 1)
    k = (target.numerator + target.denominator - 1) // target.denominator
    if k > draws:
        raise ValueError("too few calibration draws for a finite radius at this alpha")
    gen = np.random.default_rng(rng)
    pivots = gaussian_kl_pivot(n, gen.normal(size=draws), gen.chisquare(n-1, size=draws))
    radius = float(np.partition(pivots, k-1)[k-1])
    return RankRadius(radius, k, int(draws), k / (draws+1))
