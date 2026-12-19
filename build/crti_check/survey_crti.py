"""
Phase-diagram survey of the open Cr-Ti assessments (x = x(Cr)).

    python survey_crti.py OUT_DIR NAME=TDB [NAME=TDB ...]

For each TDB, with pycalphad, phases LIQUID, BCC_A2, HCP_A3 and every *LAVES phase of the file:
  - map on x = 0.01..0.99 (step 0.01), T = 800..2300 K (step 5 K) -> OUT_DIR/map_<NAME>.csv
  - TS_min, TS_min_x: congruent liquid/bcc minimum (lowest T with liquid);
  - lav_Tmax, lav_Tmax_x, lav_Tmax_phase: highest T with a Laves phase (bcc -> Laves congruent);
  - polytype sequence at x = 2/3 on a 2 K scan: C15/C36/C14 ranges (lav23_*);
  - Laves phase in equilibrium with Ti-rich bcc (x = 0.50) and Cr-rich bcc (x = 0.85) vs T:
    T at which the polytype changes (ti_side_*, cr_side_*);
  - eut_T, eut_x: beta -> alpha + Laves eutectoid (lowest T of single bcc on the Ti side);
  - tie-lines bcc/Laves at 1273 and 1473 K on both sides (x of bcc and of Laves).
Writes OUT_DIR/features.csv (one row per TDB).
"""
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

COMPS = ["CR", "TI", "VA"]
XS = np.round(np.arange(0.01, 0.991, 0.01), 3)
TS = np.arange(800, 2301, 5.0)


def phases_of(db):
    return [p for p in db.phases if p in ("LIQUID", "BCC_A2", "HCP_A3") or "LAVES" in p]


def eq(db, ph, x, T):
    return equilibrium(db, COMPS, ph, {v.X("CR"): x, v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 500})


def sets(e):
    """phase-set strings, shape (T, x); BCC#2 etc. -> repeated names."""
    P = e.Phase.values.squeeze(axis=(0, 1)) if e.Phase.values.ndim > 3 else e.Phase.values
    P = e.Phase.values[0, 0]
    F = e.NP.values[0, 0]
    out = np.empty(P.shape[:2], dtype=object)
    for i in range(P.shape[0]):
        for j in range(P.shape[1]):
            out[i, j] = "+".join(sorted(p for p, f in zip(P[i, j], F[i, j]) if p and f > 1e-4))
    return out


def tie(db, ph, x, T):
    e = eq(db, ph, x, float(T))
    P = e.Phase.values.ravel()
    F = e.NP.values.ravel()
    X = e.X.sel(component="CR").values.ravel()
    return {p: round(float(xx), 4) for p, f, xx in zip(P, F, X) if p and f > 1e-4}


def lav_name(s):
    return "+".join(p.replace("_LAVES", "") for p in s.split("+") if "LAVES" in p) or "-"


def ranges(Ts, labels):
    """compress a T scan into 'LAB Tlo-Thi' segments."""
    seg, start = [], 0
    for i in range(1, len(Ts) + 1):
        if i == len(Ts) or labels[i] != labels[start]:
            seg.append(f"{labels[start]} {Ts[start]:.0f}-{Ts[i - 1]:.0f}")
            start = i
    return "; ".join(seg)


def changes(Ts, labels):
    return "; ".join(f"{labels[i - 1]}->{labels[i]} @{0.5 * (Ts[i - 1] + Ts[i]):.0f}"
                     for i in range(1, len(Ts)) if labels[i] != labels[i - 1])


def main(out, specs):
    os.makedirs(out, exist_ok=True)
    rows = []
    for spec in specs:
        name, path = spec.split("=", 1)
        db = Database(path)
        ph = phases_of(db)
        r = {"tdb": name, "phases": " ".join(ph)}
        m = sets(eq(db, ph, XS, TS))
        pd.DataFrame([{"T": T, "x": x, "phases": m[i, j]} for i, T in enumerate(TS) for j, x in enumerate(XS)]
                     ).to_csv(os.path.join(out, f"map_{name}.csv"), index=False)
        liq = np.array([["LIQUID" in s for s in row] for row in m])
        i, j = np.unravel_index(np.argmax(np.where(liq, -TS[:, None], -1e9)), liq.shape)
        # lowest T with liquid at each x, then its minimum over x
        tsol = np.array([TS[np.argmax(liq[:, j])] if liq[:, j].any() else np.nan for j in range(len(XS))])
        k = int(np.nanargmin(tsol))
        r["TS_min"], r["TS_min_x"] = tsol[k], XS[k]
        lav = np.array([["LAVES" in s for s in row] for row in m])
        if lav.any():
            it = max(np.where(lav.any(axis=1))[0])
            jx = np.where(lav[it])[0]
            r["lav_Tmax"] = TS[it]
            r["lav_Tmax_x"] = float(np.mean(XS[jx]))
            r["lav_Tmax_phase"] = lav_name(m[it, jx[len(jx) // 2]])
        # x = 2/3 scan
        T2 = np.arange(800, 2000, 2.0)
        s23 = sets(eq(db, ph, 2 / 3, T2))[:, 0]
        r["lav23"] = ranges(T2, [lav_name(s) if "LAVES" in s else s.replace("_A2", "").replace("_A3", "") for s in s23])
        for side, x in (("ti_side", 0.50), ("cr_side", 0.85)):
            ss = sets(eq(db, ph, x, T2))[:, 0]
            r[side] = changes(T2, [s.replace("_LAVES", "").replace("_A2", "").replace("_A3", "") for s in ss])
        # eutectoid: lowest T at which single bcc exists for x < 0.4
        sb = [(T, x) for i, T in enumerate(TS) for j, x in enumerate(XS) if x < 0.4 and m[i, j] == "BCC_A2"]
        tmin = min(T for T, _ in sb)
        r["eut_T"] = tmin
        r["eut_x"] = float(np.mean([x for T, x in sb if T == tmin]))
        for T in (1273, 1473):
            for side, x in (("Ti", 0.5), ("Cr", 0.85)):
                t = tie(db, ph, x, T)
                r[f"tie{T}_{side}"] = " ".join(f"{p.replace('_LAVES', '').replace('_A2', '')}={xx}" for p, xx in sorted(t.items()))
        rows.append(r)
        print(r, flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(out, "features.csv"), index=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
