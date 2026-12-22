"""
Equilibrium phases of RHEA9 at the anneal/sintering temperature of each alloy in annealed_benchmark.csv.

    python run_annealed.py ../../database/RHEA9-SGTE.tdb annealed_rhea9.csv [--workers 4] [--missing]

--missing computes only the entries that are not yet in the output file. Do not use it after a database change.

Uses the screening engine of ../../calphad_screen.py (seeded repeated equilibria, so that bcc
miscibility gaps are found), with the anneal temperatures added to its report temperatures.
"""
import argparse
import os
import re
import sys
from multiprocessing import Pool

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import calphad_screen as cs  # noqa: E402


def parse(name):
    parts = re.findall(r"([A-Z][a-z]?)([0-9.]*)", name)
    x = {e: float(n) if n else 1.0 for e, n in parts}
    s = sum(x.values())
    return {e: v / s for e, v in x.items()}


def _job(job):
    i, x, temps = job
    cs.REPORT_T = temps          # only the temperatures at which this alloy was annealed
    return cs.screen_alloy((i, x))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tdb")
    ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--missing", action="store_true")
    a = ap.parse_args()
    b = pd.read_csv(os.path.join(HERE, "annealed_benchmark.csv"), comment="#")
    old = {}
    if a.missing and os.path.exists(a.out):
        old = {(r["alloy"], r["T_K"]): r for r in pd.read_csv(a.out).to_dict("records")}
    comps = b[[k not in old for k in zip(b.alloy, b.T_K)]].alloy.unique()
    temps = {c: sorted(set(float(t) for t in b.T_K[b.alloy == c])) for c in comps}
    jobs = [(i, parse(c), temps[c]) for i, c in enumerate(comps)]
    with Pool(a.workers, initializer=cs._init, initargs=(a.tdb,)) as pool:
        recs = {r["row"]: r for r in pool.imap_unordered(_job, jobs, chunksize=1)}
    rows = []
    for _, r in b.iterrows():
        if (r.alloy, r.T_K) in old:
            rows.append({**old[(r.alloy, r.T_K)], "observed": r.observed, "exclude": r.exclude, "note": r.note})
            continue
        rec = recs[list(comps).index(r.alloy)]
        tag = f"{int(r.T_K)}K"
        rows.append(dict(alloy=r.alloy, T_K=r.T_K, process=r.process, observed=r.observed,
                         T_solidus_K=rec.get("T_solidus_K"), T_solvus_K=rec.get("T_solvus_K"),
                         first_second_phase=rec.get("first_second_phase"),
                         predicted=rec.get(f"phases_{tag}"), bcc_frac=rec.get(f"bcc_frac_{tag}"),
                         laves_frac=rec.get(f"laves_frac_{tag}"), hcp_frac=rec.get(f"hcp_frac_{tag}"),
                         status=rec.get("status"), exclude=r.exclude, note=r.note))
    pd.DataFrame(rows).to_csv(a.out, index=False)
    print(pd.DataFrame(rows)[["alloy", "T_K", "observed", "predicted", "T_solvus_K"]].to_string())


if __name__ == "__main__":
    main()
