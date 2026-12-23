"""Alloys with Cr, Nb and V together in the test sets: current RHEA9 against a trial database -> applied_<name>.csv.

    python apply.py trial.tdb name      (all other alloys cannot change)
"""
import os
import sys
from multiprocessing import Pool

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "..")
sys.path[:0] = [R, os.path.join(R, "validation", "annealed")]
import calphad_screen as cs  # noqa: E402
from run_annealed import parse  # noqa: E402

E9 = "Cr Hf Mo Nb Ta Ti V W Zr".split()


def job(j):
    i, x, T = j
    cs.REPORT_T = T
    return cs.screen_alloy((i, x))


if __name__ == "__main__":
    J, rows = [], []
    b = pd.read_csv(os.path.join(R, "validation", "annealed", "annealed_benchmark.csv"), comment="#")
    o = pd.read_csv(os.path.join(R, "validation", "annealed", "annealed_rhea9.csv"))
    for k, r in b.iterrows():
        x = parse(r.alloy)
        if {"Cr", "Nb", "V"} <= set(x):
            q = o[(o.alloy == r.alloy) & (o.T_K == r.T_K)].iloc[0]
            rows.append(dict(set="annealed", alloy=r.alloy, T_K=r.T_K, observed=r.observed, exclude=r.exclude, old=q.predicted, old_laves=q.laves_frac))
            J.append((len(J), x, [float(r.T_K)]))
    for t in "ABC":
        d = pd.read_csv(os.path.join(R, "ml", "data", f"tier{t}.csv" if t == "A" else f"tier{t}_calphad.csv"))
        lab = d if t == "A" else pd.read_csv(os.path.join(R, "ml", "data", f"tier{t}_labels.csv"))
        assert len(lab) == len(d)
        for k, r in d.iterrows():
            if min(r.Cr, r.Nb, r.V) > 0:
                s = sum(r[e] for e in E9)
                rows.append(dict(set="tier" + t, alloy=" ".join(f"{e}{100 * r[e] / s:.3g}" for e in E9 if r[e] > 0), observed={0: "BCC", 1: "multiphase"}[int(lab.multiphase[k])],
                                 old=f"{r.first_second_phase}", old_window=r.bcc_window_K))
                J.append((len(J), {e: r[e] / s for e in E9 if r[e] > 0}, [1273.0]))
    print(len(J), "alloys", pd.Series([r["set"] for r in rows]).value_counts().to_dict(), flush=True)
    with Pool(4, initializer=cs._init, initargs=(sys.argv[1],)) as p:
        rec = {r["row"]: r for r in p.imap_unordered(job, J, chunksize=1)}
    for k, r in enumerate(rows):
        q, T = rec[k], int(J[k][2][0])
        r.update(new=q[f"phases_{T}K"] if r["set"] == "annealed" else q["first_second_phase"], new_laves=q[f"laves_frac_{T}K"],
                 new_window=q["bcc_window_K"], T_solidus_K=q["T_solidus_K"], status=q["status"])
    pd.DataFrame(rows).to_csv(os.path.join(HERE, f"applied_{sys.argv[2]}.csv"), index=False, lineterminator="\n")
