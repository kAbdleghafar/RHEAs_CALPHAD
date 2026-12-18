"""
Survey of the six Mo-Ta assessments in the SGTE collection.

    python survey.py SGTE_DATASET_DIR OUT_CSV [extra.tdb ...]

Mo-Ta is isomorphous (liquid and a continuous bcc solid solution), so what matters for the
RHEA database is the bcc excess Gibbs energy, and the only phase-diagram feature is the narrow
liquidus/solidus lens. For each TDB, with BCC_A2 only (B2 ordering is not in RHEA9):
  - bcc enthalpy of mixing at 300 K at x(Ta) = 0.25, 0.5, 0.625, 0.75 (the DFT compositions);
  - bcc excess Gibbs energy at x(Ta) = 0.5 at 1200, 1500, 1800 and 2100 K, and at 1200 K at
    x(Ta) = 0.25, 0.5, 0.75;
  - liquidus and solidus at x(Ta) = 0.1..0.9, from the LIQUID-BCC_A2 common tangent.
"""
import glob
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate

R = 8.314462618
DFT = pd.DataFrame({"x_Ta": [0.25, 0.5, 0.625, 0.75, 0.5],
                    "dH": [-9.57, -10.93, -9.17, -6.78, -15.64],
                    "source": ["ML_RHEAs"] * 4 + ["Marker2018"]})
XG = np.linspace(1e-5, 1 - 1e-5, 2001)


def gm(db, ph, T, x, out="GM"):
    pts = np.column_stack([1 - x, x, np.ones_like(x)]) if ph != "LIQUID" else np.column_stack([1 - x, x])
    r = calculate(db, ["MO", "TA", "VA"], ph, T=T, P=101325, N=1, points=pts, output=out)
    return getattr(r, out).values.squeeze()


def g_excess(db, T, x):
    g = gm(db, "BCC_A2", T, np.array([1e-12, x, 1 - 1e-12]))
    ideal = R * T * (x * np.log(x) + (1 - x) * np.log(1 - x))
    return (g[1] - (1 - x) * g[0] - x * g[2] - ideal) / 1e3


def hmix(db, x):
    h = gm(db, "BCC_A2", 300, np.concatenate([[1e-12], x, [1 - 1e-12]]), "HM")
    return (h[1:-1] - (1 - x) * h[0] - x * h[-1]) / 1e3


def lens(db, Ts=np.arange(2850, 3320, 1.0)):
    """Liquidus/solidus by the lower convex hull of G(liq) and G(bcc) on XG at each T."""
    sol, liq = {}, {}
    for T in Ts:
        gl, gb = gm(db, "LIQUID", T, XG), gm(db, "BCC_A2", T, XG)
        xs = np.concatenate([XG, XG]); gs = np.concatenate([gb, gl]); lab = np.r_[np.zeros(len(XG)), np.ones(len(XG))]
        o = np.lexsort((gs, xs)); xs, gs, lab = xs[o], gs[o], lab[o]
        h = []
        for i in range(len(xs)):
            while len(h) >= 2 and (xs[h[-1]] - xs[h[-2]]) * (gs[i] - gs[h[-2]]) - (gs[h[-1]] - gs[h[-2]]) * (xs[i] - xs[h[-2]]) <= 0:
                h.pop()
            h.append(i)
        for a, b in zip(h[:-1], h[1:]):
            if lab[a] != lab[b] and xs[b] - xs[a] > 2 * (XG[1] - XG[0]):
                xb, xl = (xs[a], xs[b]) if lab[a] == 0 else (xs[b], xs[a])
                sol[T], liq[T] = xb, xl
    out = {}
    T_sorted = sorted(sol)
    for x in np.round(np.arange(0.1, 0.91, 0.1), 1):
        # liquidus: T where x_liq(T) = x; solidus: T where x_bcc(T) = x (both increase with T)
        tl = [T for T in T_sorted if liq[T] <= x]
        ts = [T for T in T_sorted if sol[T] <= x]
        out[f"TL_{x:.1f}"] = max(tl) if tl else np.nan
        out[f"TS_{x:.1f}"] = max(ts) if ts else np.nan
    return out


def main(sgte_dir, out_csv, extra):
    rows, hrows = [], []
    for f in sorted(glob.glob(os.path.join(sgte_dir, "MoTa-*.tdb"))) + extra:
        name = os.path.splitext(os.path.basename(f))[0]
        db = Database(f)
        h = hmix(db, DFT.x_Ta.to_numpy())
        hrows += [{"tdb": name, "x_Ta": x, "source": s, "dH_DFT": d, "dH_CALPHAD": round(c, 2)} for x, s, d, c in zip(DFT.x_Ta, DFT.source, DFT.dH, h)]
        r = {"tdb": name, "dH_0.5_300K": round(float(hmix(db, np.array([0.5]))[0]), 2)}
        for T in (1200, 1500, 1800, 2100):
            r[f"Gex_0.5_{T}K"] = round(g_excess(db, T, 0.5), 2)
        for x in (0.25, 0.5, 0.75):
            r[f"Gex1200_{x}"] = round(g_excess(db, 1200, x), 2)
        r.update(lens(db))
        rows.append(r)
        print(r, flush=True)
    pd.DataFrame(rows).to_csv(out_csv, index=False)
    pd.DataFrame(hrows).to_csv(out_csv.replace(".csv", "_hmix.csv"), index=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
