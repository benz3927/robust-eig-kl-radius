"""Exp 13 - Why did Exp 12 tie? A sign prediction for the common-radius rule.

First-order, a common radius eps turns each design's score into
    mean_k - sqrt(2 eps) * sd_k,
a penalty on the spread of the design's per-theta terms. So a positive radius shifts choices
toward the LOWER-spread design, whichever design is truly better.

Provisional prediction in the initial experiment: design 0 has lower TRUE d spread.
The empirical penalty uses noisy trace spread instead; these can reverse order.
The new diagnostics distinguish them, so this is not a test of the expansion itself.
 - multipliers where design 0 is the better design  -> positive radius helps a little
 - multipliers where design 1 is the better design  -> positive radius HURTS
Same budget, estimators and rule as Exp 12; new seeds; nothing tuned.

Outcome: the prediction held for the large fixed radius 0.2 at multipliers >= 1.04, but NOT
cleanly for the small adaptive radius (it still helped at 1.12) and not for 0.2 at 0.96.
So spread-penalty is only part of the mechanism. See ai_log/2026-11-29_proof_check_and_tie.md.
"""
import csv, json, sys, os
import numpy as np
from scipy.stats import norm
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from src.q01_selection import channel_traces, channel_eig, robust_mean_batch, capped_discrepancy_radius

plan = json.load(open(os.path.join(ROOT, "research", "q01_confirmation_plan.json")))
base = np.asarray(plan["channels"]); N, M, N2 = 60, 5, plan["N2"]
REPS, SEED = 20000, 20261129
fixed = [0.01, 0.05, 0.2]
rows = []
comparisons, choice_rows, spread_rows = [], [], []
critical = norm.ppf(1 - 0.05 / (2 * 25))  # 20 rule comparisons + 5 plotted fixed-.2 vs zero
for si, mult in enumerate([0.96, 1.0, 1.04, 1.08, 1.12]):
    ch = base.copy(); ch[1] = (1 - mult) / 4 + mult * base[1]
    assert np.all(ch > 0)
    truth = channel_eig(ch); best = int(truth.argmax())
    marg = ch.mean(axis=1); sd = np.sum(ch * np.log(ch / marg[:, None, :]), axis=-1).std(axis=1)
    picks, radius_batches, noisy_sds = [], [], []
    for start in range(0, REPS, 250):
        u, l, cost = channel_traces(ch, N, M, n2=N2, reps=250, rng=SEED + 100000 * si + start)
        assert cost == 2 * N * N2 * (M + 1) == 7200
        e = capped_discrepancy_radius(u, l)
        radius_batches.append(e)
        noisy_sds.append(u.std(axis=-1, ddof=1))
        sc = [u.mean(-1), robust_mean_batch(u, e[:, None])] + [robust_mean_batch(u, x) for x in fixed]
        picks.append(np.stack([s.argmax(-1) for s in sc], -1))
    picks = np.concatenate(picks); reg = truth.max() - truth[picks]
    radii = np.concatenate(radius_batches)
    spread = np.concatenate(noisy_sds)
    spread_rows.append([mult, sd[0], sd[1], *spread.mean(axis=0), float(np.mean(spread[:,0] < spread[:,1]))])
    names = ["zero", "capped discrepancy", "fixed .01", "fixed .05", "fixed .2"]
    for j, name in enumerate(names):
        if j == 1: continue
        gain = reg[:,j] - reg[:,1]
        se = gain.std(ddof=1) / np.sqrt(REPS)
        comparisons.append([mult, name, REPS, cost, gain.mean(), se, gain.mean()-critical*se, gain.mean()+critical*se, critical])
    for r in range(REPS):
        choice_rows.append([mult, r, radii[r], cost, *picks[r]])
    rate = (picks == best).mean(0)
    for j, name in enumerate(["zero", "capped discrepancy", "fixed .01", "fixed .05", "fixed .2"]):
        gain = reg[:, 0] - reg[:, j]; se = gain.std(ddof=1) / np.sqrt(REPS)
        rows.append([mult, best, int(sd.argmin()), truth[0], truth[1], sd[0], sd[1], name, rate[j], reg[:, j].mean(), gain.mean(), se])
    print(f"mult={mult}: EIG={np.round(truth,4)} best=design {best}, lower-spread=design {int(sd.argmin())} | "
          + " ".join(f"{n}={r:.4f}" for n, r in zip(["zero","rule",".01",".05",".2"], rate))
          + f" | rule-zero gain={rows[-4][10]:+.6f} (z={rows[-4][10]/rows[-4][11]:+.1f}), fixed.2-zero z={rows[-1][10]/rows[-1][11]:+.1f}", flush=True)
os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
with open(os.path.join(ROOT, "results", "13_sign_prediction.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["multiplier","best_design","lower_spread_design","eig0","eig1","sd0","sd1","method","optimal_pick_rate","mean_regret","gain_over_zero","gain_se"]); w.writerows(rows)

for filename, header, data in [
    ("13_rule_comparisons.csv", ["multiplier","comparator","reps","likelihood_budget","rule_eig_gain","gain_se","adjusted95_lo","adjusted95_hi","normal_critical"], comparisons),
    ("13_sign_choices.csv", ["multiplier","rep","eps","likelihood_budget","pick_zero","pick_rule","pick_fixed01","pick_fixed05","pick_fixed2"], choice_rows),
    ("13_spread_diagnostics.csv", ["multiplier","true_d_sd0","true_d_sd1","mean_noisy_trace_sd0","mean_noisy_trace_sd1","fraction_noisy_sd0_below_sd1"], spread_rows)]:
    with open(os.path.join(ROOT,"results",filename),"w",newline="") as f:
        w=csv.writer(f);w.writerow(header);w.writerows(data)
print("Saved paired rule comparisons with 25-comparison Bonferroni normal intervals, raw choices and noisy-spread diagnostics.",flush=True)

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = np.array([[r[0], r[1], r[10], r[11]] for r in rows if r[7] in ("capped discrepancy",)], float)
R2 = np.array([[r[0], r[1], r[10], r[11]] for r in rows if r[7] == "fixed .2"], float)
fig, ax = plt.subplots(figsize=(7, 4))
ax.errorbar(R[:, 0], R[:, 2], yerr=critical * R[:, 3], fmt="o-", capsize=3, label="capped-discrepancy rule")
ax.errorbar(R2[:, 0], R2[:, 2], yerr=critical * R2[:, 3], fmt="s--", capsize=3, label="fixed eps = 0.2")
ax.axhline(0, color="k", lw=0.8)
flip = [m for m, b in zip(R[:, 0], R[:, 1]) if b == 1]
if flip: ax.axvspan(min(flip) - 0.02, max(R[:, 0]) + 0.02, color="tab:red", alpha=0.08, label="nominal winner has higher true d spread")
ax.set_xlabel("multiplier of design 1's signal"); ax.set_ylabel("nominal EIG gain over zero radius (nats)")
ax.set_title("Equal-work gains (adjusted 95% Monte Carlo intervals, 20,000 runs)", fontsize=10); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "results", "13_sign_prediction.png"), dpi=150)

# The sign prediction used population d spread, while the actual score expansion
# uses the noisy u traces. The saved diagnostics distinguish these quantities.
