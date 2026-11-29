"""Exp 15 - Independent confirmation of Exp 14 for Q01 part (ii).

Plan frozen and git-committed (68e67a3) before running: research/q01_confirmation_plan_exp15.md.
Identical to Exp 14 except: new seed, output names, and the pre-chosen analysis
(intersection-union test: confirmed iff every one-sided z > 1.645). Run once.
Usage: python experiments/15_confirmation.py            (all 9 cells, ~4 min)
"""
import csv, json, os, sys
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from src.q01_selection import channel_traces, channel_eig, robust_mean_batch, capped_discrepancy_radius

plan = json.load(open(os.path.join(ROOT, "research", "q01_confirmation_plan.json")))
base = np.asarray(plan["channels"]); N2 = plan["N2"]
MULTS = [0.96, 1.00, 1.04]
BUDGETS = [(60, 5, 20000), (120, 11, 10000), (240, 23, 10000)]
FIXED = [0.0, 0.01, 0.05, 0.2]
SEED = 20261201
Z = 2.4977054744                      # Bonferroni over 4 comparators, two-sided 95%
RES = os.path.join(ROOT, "results"); os.makedirs(RES, exist_ok=True)
CELLS = os.path.join(RES, "15_confirmation_cells.csv")
HEAD = ["multiplier", "N", "M", "reps", "budget", "best_design", "median_eps", "rate_rule"] + \
       [f"rate_fixed_{e}" for e in FIXED] + [x for e in FIXED for x in (f"gain_vs_{e}", f"se_vs_{e}")]


def run_model(mi, mult):
    ch = base.copy(); ch[1] = (1 - mult) / 4 + mult * base[1]
    assert np.all(ch > 0)
    truth = channel_eig(ch); best = int(truth.argmax()); out = []
    for bi, (n, m, reps) in enumerate(BUDGETS):
        picks, eps_all = [], []; chunk = 250 if n <= 60 else 100
        for start in range(0, reps, chunk):
            u, l, cost = channel_traces(ch, n, m, n2=N2, reps=chunk, rng=SEED + 1_000_000 * mi + 100_000 * bi + start)
            e = capped_discrepancy_radius(u, l); eps_all.extend(e)
            sc = [robust_mean_batch(u, e[:, None])] + [robust_mean_batch(u, x) for x in FIXED]
            picks.append(np.stack([s.argmax(-1) for s in sc], -1))
        picks = np.concatenate(picks); q = truth[picks]
        row = [mult, n, m, reps, cost, best, float(np.median(eps_all))] + [float(np.mean(picks[:, j] == best)) for j in range(5)]
        for j in range(1, 5):
            g = q[:, 0] - q[:, j]; row += [float(g.mean()), float(g.std(ddof=1) / np.sqrt(reps))]
        out.append(row)
        print(f"mult={mult} N={n} M={m} B={cost} reps={reps} eps~{row[6]:.4f} | pick rates rule={row[7]:.4f} "
              + " ".join(f"eps{e}={r:.4f}" for e, r in zip(FIXED, row[8:12])), flush=True)
    return out


def summary():
    rows = [r for r in csv.DictReader(open(CELLS))]
    assert len(rows) == 9, f"need 9 cells, have {len(rows)}"
    res = []; print("\nPrimary outcome: equal-weight mean gain of the rule over each comparator (nats)")
    for e in FIXED:
        g = np.array([float(r[f"gain_vs_{e}"]) for r in rows]); se = np.array([float(r[f"se_vs_{e}"]) for r in rows])
        G = g.mean(); S = np.sqrt((se**2).sum()) / len(g)
        res.append([e, G, S, G - Z * S, G + Z * S])
        print(f"  rule vs fixed eps={e:<5}: G={G:+.6f}  adjusted 95% [{G - Z*S:+.6f}, {G + Z*S:+.6f}]")
    zs = [r[1] / r[2] for r in res]
    from math import erfc, sqrt
    ps = [0.5 * erfc(z / sqrt(2)) for z in zs]
    verdict = "CONFIRMED" if min(zs) > 1.645 else "NOT CONFIRMED"
    for r, z, pv in zip(res, zs, ps): print(f"  eps={r[0]:<5} one-sided z={z:+.2f} p={pv:.5f}")
    print(f"Intersection-union test: min z = {min(zs):+.2f}, max p = {max(ps):.5f}")
    print("Verdict under the frozen criterion:", verdict)
    res = [r + [z, pv] for r, z, pv in zip(res, zs, ps)]
    with open(os.path.join(RES, "15_confirmation_summary.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["comparator_eps", "mean_gain", "se", "bonf95_lo", "bonf95_hi", "one_sided_z", "one_sided_p", "verdict"])
        w.writerows([r + [verdict] for r in res])
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.2))
    x = np.arange(9); lab = [f"{r['multiplier']}\nN={r['N']}" for r in rows]
    for k, e in enumerate(FIXED):
        g = np.array([float(r[f"gain_vs_{e}"]) for r in rows]); se = np.array([float(r[f"se_vs_{e}"]) for r in rows])
        ax[0].errorbar(x + 0.18 * (k - 1.5), g, yerr=1.96 * se, fmt="o", ms=4, capsize=2, label=f"vs fixed eps={e}")
    ax[0].axhline(0, color="k", lw=0.8); ax[0].set_xticks(x, lab, fontsize=7)
    ax[0].set_ylabel("rule minus comparator, nominal EIG (nats)"); ax[0].set_title("All 36 cell-level gains (unadjusted 95%)", fontsize=10)
    ax[0].legend(fontsize=7)
    R = np.array(res); ax[1].errorbar(range(4), R[:, 1], yerr=Z * R[:, 2], fmt="s", capsize=4)
    ax[1].axhline(0, color="k", lw=0.8); ax[1].set_xticks(range(4), [f"eps={e}" for e in FIXED])
    ax[1].set_ylabel("mean gain over the 9 cells (nats)"); ax[1].set_title(f"Mean gains (Bonferroni 95% shown): {verdict}", fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(RES, "15_confirmation.png"), dpi=150)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    if arg != "summary":
        todo = MULTS if arg == "all" else [float(arg)]
        if arg == "all" and os.path.exists(CELLS): os.remove(CELLS)
        for mult in todo:
            out = run_model(MULTS.index(mult), mult); new = not os.path.exists(CELLS)
            with open(CELLS, "a", newline="") as f:
                w = csv.writer(f)
                if new: w.writerow(HEAD)
                w.writerows(out)
    if arg in ("all", "summary"): summary()
