"""
Rescore both benchmarks with the C15 driving forces of vw_sensitivity.py.

    python score_sensitivity.py driving_forces.csv sensitivity.md

C15 is added to the predicted phases of an annealed entry when its driving force is above 5 J/mol of atoms. For an
as-cast/ML alloy the new solvus is the highest calculated temperature with C15, if that is above the old solvus.
"""
import os
import sys

import pandas as pd
from sklearn.metrics import matthews_corrcoef as mcc, roc_auc_score

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "validation", "annealed"))
from score_annealed import obs_types, pred_types  # noqa: E402

TOL = 5.0


def main(path, out):
    d = pd.read_csv(path)
    a = pd.read_csv(os.path.join(ROOT, "validation", "annealed", "annealed_rhea9.csv"))
    u = a[~a.exclude].reset_index(drop=True)
    single = u.observed.str.strip() == "BCC"
    ann = d[d.kind == "annealed"].set_index(["alloy", "T_K"])
    f = pd.read_csv(os.path.join(ROOT, "ml", "data", "features.csv"))
    f["solidus"] = f.bcc_window_K / (1 - f.solvus_over_solidus)
    L = ["# V- and W-Laves sensitivity: scores\n", "## Annealed benchmark (92 scored entries)\n",
         "| variant | class accuracy | single bcc kept | second phase found | right type of second phase |", "|---|---|---|---|---|"]
    changes, ml, moved = [], [], []
    for n in ("RHEA9", "medium", "strong"):
        pred = [p + "+C15_LAVES" if (al, float(T)) in ann.index and ann.loc[(al, float(T)), n] > TOL and "LAVES" not in p else p
                for al, T, p in zip(u.alloy, u.T_K, u.predicted)]
        ps = pd.Series(pred) == "BCC_A2"
        ty = pd.Series([not s and not q and obs_types(o) <= pred_types(p) for s, q, o, p in zip(single, ps, u.observed, pred)])
        L.append(f"| {n} | {(ps == single).mean():.2f} ({(ps == single).sum()}/{len(u)}) | {(ps & single).sum()}/{single.sum()} | "
                 f"{(~ps & ~single).sum()}/{(~single).sum()} | {ty.sum()}/{(~single).sum()} |")
        for i, p in enumerate(pred):
            if p != u.predicted[i]:
                ok = "yes" if (ty[i] or (single[i] and ps[i])) else "no"
                changes.append(f"| {n} | {u.alloy[i]} | {u.T_K[i]:.0f} | {u.observed[i]} | {u.predicted[i]} | {p} | {ok} |")
        w, s = f.bcc_window_K.copy(), f.solvus_over_solidus.copy()
        for key, q in d[(d.kind == "ascast") & (d[n] > TOL)].groupby("alloy"):
            i = f.index[f.key == key][0]
            if q.T_K.max() > f.solidus[i] - w[i] + 1:
                w[i], s[i] = f.solidus[i] - q.T_K.max(), q.T_K.max() / f.solidus[i]
                if n != "RHEA9":
                    moved.append(f"| {n} | {key} | {f.tier[i]} | {'multiphase' if f.multiphase[i] else 'single bcc'} | "
                                 f"{f.bcc_window_K[i]:.0f} | {w[i]:.0f} |")
        for name, m in (("tier A (60)", f.tier == "A"), ("tiers A + C (82, checked labels)", f.tier.isin(["A", "C"])),
                        ("all (200)", f.tier != "")):
            y, r = f.multiphase[m], w[m] < 100
            t0 = r | (f.T0_bcc_hcp_K[m] > 600)
            ml.append(f"| {name} | {n} | {(r == y).mean():.2f} | {mcc(y, r):.2f} | {mcc(y, t0):.2f} | {roc_auc_score(y, s[m]):.2f} |")
    L += ["\nEntries that change:\n", "| variant | alloy | T (K) | observed | RHEA9 | variant gives | right |", "|---|---|---|---|---|---|---|"] + changes
    L += ["\n## As-cast and ML alloys (no training)\n",
          "| alloys | variant | accuracy, window rule | MCC, window rule | MCC, window or T0 rule | AUC, solvus/solidus |", "|---|---|---|---|---|---|"] + sorted(ml, key=lambda r: r.split("|")[1])
    L += ["\nAlloys whose single-bcc window shrinks (resolution 100-150 K):\n",
          "| variant | alloy | tier | observed | window in RHEA9 (K) | window in variant (K) |", "|---|---|---|---|---|---|"] + moved
    with open(out, "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
