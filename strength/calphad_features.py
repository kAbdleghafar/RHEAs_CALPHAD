"""
RHEA9 features of every alloy in data/*.csv -> data/calphad.csv (one row per alloy) and data/at_T.csv (alloy, temperature).

    python calphad_features.py        (about 40 minutes on 4 cores; finished alloys are kept in data/calphad.partial.jsonl)

data/calphad.csv  solidus, liquidus, solvus, single-bcc window, first second phase, state at 1273 K (calphad_screen.py), T0(bcc/hcp) and the Scheil
                  quantities of ../ml/ (taken from ../ml/data/scheil.csv where the alloy is there).
data/at_T.csv     phases at the test temperature. Below 1273 K the state at 1273 K is used: diffusion is too slow for equilibrium during a short test.
"""
import glob
import json
import os
import re
import sys
import time
from multiprocessing import Pool

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path[:0] = [ROOT, os.path.join(ROOT, "ml")]
import calphad_screen as cs  # noqa: E402
import scheil  # noqa: E402
import t0  # noqa: E402

TDB = os.path.join(ROOT, "database", "RHEA9-SGTE.tdb")
PART = os.path.join(HERE, "data", "calphad.partial.jsonl")
T_EQ = 1273.0
SCH = ["scheil_range_K", "scheil_da_rel", "scheil_nonbcc_frac", "scheil_bcc2_frac"]


def comp(name):
    return {e: float(v) for e, v in re.findall(r"([A-Z][a-z]?)([\d.]+)", name)}


def norm(name):
    return " ".join(f"{e}{v:.3f}" for e, v in comp(name).items())


def job(a):
    alloy, temps, known = a
    t = time.time()
    x = comp(alloy)
    s = sum(x.values())
    x = {e: v / s for e, v in x.items()}
    cs.REPORT_T = sorted({T_EQ, *temps})
    r = cs.screen_alloy((0, x))
    full = {e: x.get(e, 0.0) for e in t0.ELEMENTS}
    dg = t0.gibbs(cs._W["db"], full, "HCP_A3") - t0.gibbs(cs._W["db"], full, "BCC_A2")
    below = t0.T[(dg < 0) & (t0.T < r["T_solidus_K"])]
    r["T0_bcc_hcp_K"] = float(below.max()) if len(below) else 300.0
    if known is None:
        path, t_end, fl = scheil.simulate(x, r["T_liquidus_K"])
        known = {k: scheil.summarise(alloy, x, r["T_liquidus_K"], path, t_end, fl).get(k) for k in SCH}
    r.update(known, alloy=alloy, seconds=round(time.time() - t, 1))
    return {k: (v.item() if hasattr(v, "item") else v) for k, v in r.items()}


def main():
    d = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(HERE, "data", "train*.csv")) + glob.glob(os.path.join(HERE, "data", "external*.csv"))])
    k = pd.read_csv(os.path.join(ROOT, "ml", "data", "scheil.csv"))
    k = {norm(r["key"]): {c: r[c] for c in SCH} for r in k.to_dict("records")}
    done = [json.loads(q) for q in open(PART)] if os.path.exists(PART) else []
    have = {r["alloy"] for r in done}
    jobs = [(a, [float(round(T)) for T in g.T_K.unique() if T > T_EQ + 1], k.get(norm(a))) for a, g in d.groupby("alloy") if a not in have]
    jobs.sort(key=lambda j: -len(comp(j[0])))
    print(len(jobs), "alloys to run,", len(have), "done", flush=True)
    t = time.time()
    with Pool(4, initializer=cs._init, initargs=(TDB,)) as pool, open(PART, "a") as f:
        for n, r in enumerate(pool.imap_unordered(job, jobs, chunksize=1), 1):
            done.append(r)
            f.write(json.dumps(r) + "\n")
            f.flush()
            if n % 10 == 0 or n == len(jobs):
                print(f"{n}/{len(jobs)} {(time.time() - t) / 60:.1f} min", flush=True)
    rows, at = [], []
    for r in sorted(done, key=lambda r: r["alloy"]):
        f, p = r["first_second_phase"], r["phases_1273K"]
        rows.append(dict(alloy=r["alloy"], T_solidus_K=r["T_solidus_K"], T_liquidus_K=r["T_liquidus_K"], freezing_range_K=r["freezing_range_K"], T_solvus_K=r["T_solvus_K"],
                         bcc_window_K=r["bcc_window_K"], solvus_over_solidus=r["T_solvus_K"] / r["T_solidus_K"], first_laves=int("LAVES" in f), first_hcp=int("HCP" in f),
                         first_bcc2=int("BCC_A2#2" in f), T0_bcc_hcp_K=r["T0_bcc_hcp_K"], laves_frac_1273K=r["laves_frac_1273K"], hcp_frac_1273K=r["hcp_frac_1273K"],
                         bcc2_1273K=int("BCC_A2#2" in p), status=r["status"], **{c: r[c] for c in SCH}))
        for c in r:
            if c.startswith("phases_"):
                q = c[7:]
                at.append(dict(alloy=r["alloy"], T_eq_K=int(q[:-1]), phases=r[c], laves_frac=r["laves_frac_" + q], hcp_frac=r["hcp_frac_" + q], bcc_frac=r["bcc_frac_" + q],
                               bcc2=int("BCC_A2#2" in r[c])))
    pd.DataFrame(rows).round(5).to_csv(os.path.join(HERE, "data", "calphad.csv"), index=False)
    pd.DataFrame(at).to_csv(os.path.join(HERE, "data", "at_T.csv"), index=False)
    print("ALLDONE", len(rows))


if __name__ == "__main__":
    main()
