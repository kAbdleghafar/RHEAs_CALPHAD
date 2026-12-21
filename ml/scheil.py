"""
Scheil (solidification-path) simulation with RHEA9: no diffusion in the solid, complete mixing in
the liquid. A rough model of the as-cast segregation between dendrites (first solid) and
interdendritic regions (last solid).

Each step lowers T by DT, computes the equilibrium of the current liquid (seeded repeated
equilibria of ../calphad_screen.py, so a bcc miscibility gap is found), removes the solid formed and
continues with the remaining liquid, until less than F_END liquid is left or nothing is liquid.

Per alloy:
  T_scheil_end_K       temperature at which the liquid falls below F_END
  scheil_range_K       T_liquidus - T_scheil_end
  scheil_nonbcc_frac   fraction of the solid that is not bcc (Laves, hcp, ...)
  scheil_bcc2_frac     fraction of the solid that forms as a second bcc, i.e. in a step where two
                       bcc phases coexist with the liquid (the one farther from the previous
                       primary-bcc composition)
  scheil_da_rel        Vegard lattice-parameter spread of the bcc solid, (a_p90 - a_p10)/a_mean
                       over the solid fraction: the peak splitting that coring alone gives in XRD
  first_<El>, last30_<El>  composition of the first solid and the mean of the last 30 % of solid

Vegard lattice parameters of bcc at room temperature (nm): Ti 0.3276, Zr 0.3582, Nb 0.3301, Ta 0.3303,
Mo 0.3147 (Wang & Xu, Mater. Sci. Eng. C 73 (2017) 80, Table 2); Hf 0.3559, V 0.3020, Cr 0.2884 (Fazakas
et al., Int. J. Refract. Met. Hard Mater. 47 (2014) 131, Table 1); W 0.3165.

    python scheil.py [--workers 4] [--only KEY ...]   -> data/scheil.csv, data/scheil_paths/<key>.csv
(after the tier-B screen; about 20 min for 196 alloys with 4 workers)
"""
import argparse
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
import calphad_screen as cs  # noqa: E402

TDB = os.path.join(ROOT, "database", "RHEA9-SGTE.tdb")
ELEMENTS = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
A_BCC = dict(Ti=0.3276, Zr=0.3582, Nb=0.3301, Ta=0.3303, Mo=0.3147, Hf=0.3559, V=0.3020, Cr=0.2884, W=0.3165)
DT = 10.0
F_END = 0.02
T_STOP = 900.0
X_MIN = 1e-7


def simulate(x, t_liq):
    cs._use_system(x)
    els = cs._W["els"]                       # element symbols in the system's order
    xl = dict(x)
    fl, T = 1.0, float(np.floor(t_liq / DT) * DT + DT)
    seeds, path, primary = {}, [], None
    while fl > F_END and T > T_STOP:
        T -= DT
        phs = cs._robust(xl, [T], seeds, max_passes=2)[0][1]
        liq = [p for p in phs if p[0] == "LIQUID"]
        nl = liq[0][1] if liq else 0.0
        if liq and nl > 1 - 1e-4:
            continue
        sol = [p for p in phs if p[0] != "LIQUID"]
        bcc = [p for p in sol if p[0] == "BCC_A2"]
        if primary is None and bcc:
            primary = max(bcc, key=lambda p: p[1])[2]
        second = None
        if len(bcc) >= 2:                    # two bcc phases: the second is the one farther from the matrix
            second = max(bcc, key=lambda p: np.abs(p[2] - primary).max())
        for p in sol:
            kind = ("bcc2" if p is second else "bcc") if p[0] == "BCC_A2" else p[0]
            path.append(dict(T=T, phase=kind, amount=p[1] * fl, **{e: p[2][i] for i, e in enumerate(els)}))
        if kind_matrix := [p for p in bcc if p is not second]:
            primary = max(kind_matrix, key=lambda p: p[1])[2]
        if not liq:
            fl = 0.0
            break
        fl *= nl
        xl = {e: max(float(liq[0][2][i]), X_MIN) for i, e in enumerate(els)}
        s = sum(xl.values())
        xl = {e: v / s for e, v in xl.items()}
    return pd.DataFrame(path), T, fl


def summarise(key, x, t_liq, path, t_end, fl):
    r = dict(key=key, T_scheil_end_K=t_end, scheil_range_K=t_liq - t_end, liquid_left=round(fl, 4))
    if path.empty:
        return r
    tot = path.amount.sum()
    r["scheil_nonbcc_frac"] = path.amount[~path.phase.isin(["bcc", "bcc2"])].sum() / tot
    r["scheil_bcc2_frac"] = path.amount[path.phase == "bcc2"].sum() / tot
    b = path[path.phase.isin(["bcc", "bcc2"])].copy()
    if len(b):
        b["a"] = sum(b[e] * A_BCC[e] for e in x)
        b["fs"] = (b.amount.cumsum() - b.amount / 2) / b.amount.sum()
        order = np.argsort(b.a.values)
        cw = np.cumsum(b.amount.values[order]) / b.amount.sum()
        p10, p90 = np.interp([0.1, 0.9], cw, b.a.values[order])
        r["scheil_da_rel"] = (p90 - p10) / np.average(b.a, weights=b.amount)
    first = path.iloc[0]
    cum = path.amount.cumsum() / tot
    last = path[cum > 0.7]
    for e in ELEMENTS:
        r[f"first_{e}"] = round(100 * float(first[e]), 2) if e in first else 0.0
        r[f"last30_{e}"] = round(100 * float(np.average(last[e], weights=last.amount)), 2) if e in last else 0.0
    return r


def run(job):
    key, x, t_liq = job
    t0 = time.time()
    path, t_end, fl = simulate(x, t_liq)
    os.makedirs(os.path.join(HERE, "data", "scheil_paths"), exist_ok=True)
    path.round(5).to_csv(os.path.join(HERE, "data", "scheil_paths", key.replace(" ", "_") + ".csv"), index=False)
    r = summarise(key, x, t_liq, path, t_end, fl)
    r["seconds"] = round(time.time() - t0, 1)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--missing", action="store_true", help="only alloys not yet in data/scheil.csv; keep the rest")
    a = ap.parse_args()
    a_ = pd.read_csv(os.path.join(HERE, "data", "tierA.csv"))
    b_ = pd.read_csv(os.path.join(HERE, "data", "tierB_calphad.csv"))
    b_["key"] = pd.read_csv(os.path.join(HERE, "data", "tierB_labels.csv")).key.values
    c_ = pd.read_csv(os.path.join(HERE, "data", "tierC_calphad.csv"))
    c_["key"] = c_.composition
    d = pd.concat([t[["key", "T_liquidus_K"] + ELEMENTS] for t in (a_, b_, c_)], ignore_index=True)
    d[ELEMENTS] = d[ELEMENTS].div(d[ELEMENTS].sum(axis=1), axis=0)
    if a.only:
        d = d[d.key.isin(a.only)]
    jobs = [(r.key, {e: float(r[e]) for e in ELEMENTS if r[e] > 1e-6}, float(r.T_liquidus_K)) for _, r in d.iterrows()]
    out = os.path.join(HERE, "data", "scheil.csv" if not a.only else "scheil_only.csv")
    recs, t0 = [], time.time()
    if a.missing and not a.only and os.path.exists(out):
        recs = pd.read_csv(out).to_dict("records")
        have = {r["key"] for r in recs}
        jobs = [j for j in jobs if j[0] not in have]
    with Pool(a.workers, initializer=cs._init, initargs=(TDB,)) as pool:
        for k, r in enumerate(pool.imap_unordered(run, jobs, chunksize=1), 1):
            recs.append(r)
            if k % 10 == 0 or k == len(jobs):
                pd.DataFrame(recs).to_csv(out, index=False)
                print(f"  {k}/{len(jobs)}  {(time.time() - t0) / 60:.1f} min", flush=True)
    print(pd.DataFrame(recs).drop(columns=[c for c in recs[0] if c.startswith(("first_", "last30_"))]).round(3).to_string())


if __name__ == "__main__":
    main()
