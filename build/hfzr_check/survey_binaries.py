"""
Phase-diagram survey of the Hf/Zr binaries of RHEA9 and their alternatives.

    python survey_binaries.py OUT_DIR A-B NAME=TDB [NAME=TDB ...]

For each TDB (one binary A-B, x = x(B)), with pycalphad on x = 0.02..0.98 (step 0.02) and
T = 700..3200 K (step 10 K), all phases of the file:
  - bcc enthalpy of mixing and excess Gibbs energy at x = 0.5 (300, 1200, 1800 K);
  - TL_min/TL_max and TS_min: liquidus/solidus extremes (lowest T of single liquid; lowest T
    with liquid), and at which x;
  - gap_Tmax, gap_x: highest T of a two-bcc region and its mid composition (bcc miscibility
    gap); gap_Tmin: its lowest T on the grid (monotectoid or grid bottom);
  - beta_Tmin, beta_x: minimum over x of the beta transus (lowest T from which the alloy is
    single bcc up to the solidus), where hcp is stable below it;
  - laves_Tmax: highest T at which a Laves phase is present;
  - phases at 1000 K and 1400 K (sorted unique phase sets).
Writes OUT_DIR/map_<NAME>.csv and appends one row per TDB to OUT_DIR/features.csv.
"""
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate, equilibrium, variables as v

XS = np.round(np.arange(0.02, 0.981, 0.02), 3)
TS = np.arange(700, 3201, 10.0)


def bcc_excess(db, a, b, T):
    def gm(x, out):
        pts = np.array([[1 - x, x, 1.0]])
        return float(getattr(calculate(db, [a, b, "VA"], "BCC_A2", T=T, P=101325, N=1, points=pts, output=out), out).values.squeeze())
    e = 1e-12
    out = "HM" if T == 300 else "GM"
    g = [gm(e, out), gm(0.5, out), gm(1 - e, out)]
    ideal = 0.0 if out == "HM" else 8.314462618 * T * np.log(0.5)
    return (g[1] - 0.5 * g[0] - 0.5 * g[2] - ideal) / 1e3


def phase_map(db, a, b):
    phases = [p for p in db.phases if p not in ("FCC_A1",)]
    eq = equilibrium(db, [a, b, "VA"], phases, {v.X(b): XS, v.T: TS, v.P: 101325, v.N: 1}, calc_opts={"pdens": 400})
    ph = eq.Phase.values.squeeze()
    npf = eq.NP.values.squeeze()
    m = {}
    for it, T in enumerate(TS):
        for ix, x in enumerate(XS):
            names = [p for p, f in zip(ph[it, ix], npf[it, ix]) if p and f > 1e-4]
            m[(T, x)] = tuple(sorted(names))
    return m


def features(m):
    r = {}
    tl = {x: min([T for T in TS if m[(T, x)] == ("LIQUID",)] or [np.nan]) for x in XS}
    ts = {x: min([T for T in TS if "LIQUID" in m[(T, x)]] or [np.nan]) for x in XS}
    xl = pd.Series(tl).dropna(); xs = pd.Series(ts).dropna()
    r["TL_min"], r["TL_min_x"] = xl.min(), xl.idxmin()
    r["TL_max"], r["TL_max_x"] = xl.max(), xl.idxmax()
    r["TS_min"], r["TS_min_x"] = xs.min(), xs.idxmin()
    gap = [(T, x) for (T, x), n in m.items() if n.count("BCC_A2") >= 2]
    if gap:
        tmax = max(T for T, _ in gap)
        r["gap_Tmax"] = tmax
        r["gap_x"] = float(np.mean([x for T, x in gap if T == tmax]))
        r["gap_Tmin"] = min(T for T, _ in gap)
    else:
        r["gap_Tmax"] = r["gap_x"] = r["gap_Tmin"] = np.nan
    best = (np.nan, np.nan)
    for x in XS:
        seq = [m[(T, x)] for T in TS]
        idx = [i for i, n in enumerate(seq) if n == ("BCC_A2",)]
        if not idx:
            continue
        i = max(idx)
        while i > 0 and seq[i - 1] == ("BCC_A2",):
            i -= 1
        if i > 0 and any("HCP_A3" in n for n in seq[:i]):
            if np.isnan(best[0]) or TS[i] < best[0]:
                best = (TS[i], x)
    r["beta_Tmin"], r["beta_x"] = best
    lav = [T for (T, x), n in m.items() if any("LAVES" in p for p in n)]
    r["laves_Tmax"] = max(lav) if lav else np.nan
    for T in (1000.0, 1400.0):
        r[f"phases_{int(T)}K"] = " | ".join(sorted({"+".join(n) for (t, x), n in m.items() if t == T}))
    return r


def main(out, system, specs):
    os.makedirs(out, exist_ok=True)
    a, b = system.upper().split("-")
    rows = []
    for spec in specs:
        name, path = spec.split("=", 1)
        db = Database(path)
        r = {"system": system, "tdb": name}
        for T in (300, 1200, 1800):
            r[f"bcc_{'dH' if T == 300 else 'Gex'}_0.5_{T}K"] = round(bcc_excess(db, a, b, T), 2)
        m = phase_map(db, a, b)
        pd.DataFrame([{"T": T, "x": x, "phases": "+".join(n)} for (T, x), n in m.items()]).to_csv(
            os.path.join(out, f"map_{name}.csv"), index=False)
        r.update(features(m))
        rows.append(r)
        print(r, flush=True)
    f = os.path.join(out, "features.csv")
    pd.DataFrame(rows).to_csv(f, mode="a", header=not os.path.exists(f), index=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
