"""
Compare CALPHAD screening results with as-cast phase observations.

Prediction used: an alloy "can be single BCC as cast" if the database gives a
single-phase BCC field at least WINDOW_K wide directly below the solidus
(bcc_window_K >= WINDOW_K), the same criterion as the 1000-alloy screen.
Observation: "single BCC" vs anything else (MPEA dataset labels after the curation in
curation/: column observed_class; the original label is in observed_class_mpea).

Usage: python compare_ascast.py <screening output csv> <out.md>
"""
import sys

import pandas as pd

WINDOW_K = 100.0


def auc(score, positive):
    """ROC AUC (Mann-Whitney) of score for the positive class; ties count one half."""
    p, n = score[positive].values, score[~positive].values
    if len(p) == 0 or len(n) == 0:
        return float("nan")
    return float(sum((a > b) + 0.5 * (a == b) for a in p for b in n) / (len(p) * len(n)))


def main(path, out):
    d = pd.read_csv(path)
    d = d[d["status"] == "ok"].copy()
    d["obs_single"] = d["observed_class"] == "single BCC"
    d["pred_single"] = d["bcc_window_K"] >= WINDOW_K
    d["n_el"] = (d[[c for c in ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"] if c in d]] > 0).sum(axis=1)
    d["has_new"] = (d[[c for c in ["Cr", "V", "W"] if c in d]] > 0).any(axis=1)
    L = [f"# As-cast validation ({len(d)} alloys)\n",
         f"Prediction: single-BCC window >= {WINDOW_K:.0f} K below the solidus.\n"]

    def table(sub, title):
        tp = int((sub.obs_single & sub.pred_single).sum())
        fn = int((sub.obs_single & ~sub.pred_single).sum())
        fp = int((~sub.obs_single & sub.pred_single).sum())
        tn = int((~sub.obs_single & ~sub.pred_single).sum())
        L.append(f"\n## {title} ({len(sub)} alloys)\n")
        L.append("| | predicted single BCC | predicted not |")
        L.append("|---|---|---|")
        L.append(f"| observed single BCC | {tp} | {fn} |")
        L.append(f"| observed multiphase | {fp} | {tn} |")
        acc = (tp + tn) / max(1, len(sub))
        L.append(f"\naccuracy {acc:.2f}; single-BCC recall {tp / max(1, tp + fn):.2f}; "
                 f"multiphase recall {tn / max(1, tn + fp):.2f}; "
                 f"ROC AUC of T_solvus/T_solidus {auc(sub.T_solvus_K / sub.T_solidus_K, ~sub.obs_single):.2f}")

    table(d, "All")
    table(d[~d.has_new], "Within Ti-Zr-Hf-Nb-Ta-Mo")
    table(d[d.has_new], "Containing Cr, V or W")

    cols = ["composition", "observed_microstructure", "T_solidus_K", "T_solvus_K", "bcc_window_K",
            "first_second_phase", "phases_1273K"]
    L.append("\n## Observed multiphase alloys\n")
    L.append(d[~d.obs_single][cols].to_markdown(index=False))
    L.append("\n## Observed single BCC but predicted window < %.0f K\n" % WINDOW_K)
    L.append(d[d.obs_single & ~d.pred_single][cols].to_markdown(index=False))
    L.append("\n## Window distribution of observed single-BCC alloys\n")
    L.append(d[d.obs_single]["bcc_window_K"].describe().round(0).to_frame().T.to_markdown(index=False))
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
