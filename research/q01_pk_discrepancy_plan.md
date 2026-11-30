# Exploratory PK check of the PRE-EXISTING discrepancy rule

November 29, 2026. Motivated by Exp 22, not an independent confirmation of a
newly selected winning method. One fresh run, seed root 20261215, same two budgets,
300 replicates and design grid. Reference copied from Exp 22, never used by selector.

Use src.q01_selection.capped_discrepancy_radius UNCHANGED from Exp 12:
eps=min(N^-1/2,.5*(max(mean_design(mean(u-l)),0)/mean_design(sd(u)+sd(l)))^2).
Here upper NMC and lower contrastive traces reuse all existing likelihood values;
lower evidence is (sum M independent-prior likelihoods + own likelihood)/(M+1).
No additional calls. Compare zero, schedule, plug-in, discrepancy and the same
three fixed radii. Report all results, including paired gains against fixed radii,
estimator bias, mean discrepancy radius and fraction of reference-optimal choices.
No new multipliers or tuning to true EIG. Biased NMC and unbounded scores remain
outside the bounded-unbiased proof; no claim of a validated application guarantee.
