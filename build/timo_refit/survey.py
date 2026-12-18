"""
Survey of the Mo-Ti assessments in the SGTE collection: bcc enthalpy of mixing vs DFT and the
main features of the phase diagram.

    python survey.py SGTE_DATASET_DIR OUT_DIR [extra.tdb ...]

For each TDB:
  - bcc enthalpy of mixing at 300 K (relative to bcc Mo and bcc Ti) at the DFT compositions;
  - phase-set map on x(Mo) = 0..1 (step 0.02), T = 700..3000 K (step 10 K), and from it:
    liquidus and solidus at x(Mo) = 0.1..0.9, the beta transus (lowest T of single bcc) at
    x(Mo) = 0.02..0.20, the highest T of a two-bcc region (miscibility gap), and the
    stable phases at 900 K.
"""
import glob
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate, equilibrium, variables as v

DFT = pd.DataFrame({  # bcc enthalpy of mixing, kJ/mol-atom, relative to bcc Mo and bcc Ti
    "x_Mo": [0.125, 0.1875, 0.25, 0.375, 0.5, 0.25, 0.5, 0.75],
    "dH": [-3.39, -4.79, -5.54, -6.85, -9.41, -4.35, -7.31, -7.00],
    "source": ["ML_RHEAs"] * 5 + ["Marker2018"] * 3,
})
XS = np.round(np.arange(0, 1.0001, 0.02), 3)
TS = np.arange(700, 3001, 10.0)


def hmix_bcc(db, x):
    comps = ["MO", "TI", "VA"]
    pts = np.array([[xi, 1 - xi, 1.0] for xi in x])
    h = calculate(db, comps, "BCC_A2", T=300, P=101325, N=1, points=pts, output="HM").HM.values.squeeze()
    h0 = [float(calculate(db, [e, "VA"], "BCC_A2", T=300, P=101325, N=1, output="HM").HM.values.squeeze().ravel()[0])
          for e in ("MO", "TI")]
    return (h - (x * h0[0] + (1 - x) * h0[1])) / 1e3


def phase_map(db):
    phases = [p for p in db.phases if p not in ("FCC_A1",)]
    eq = equilibrium(db, ["MO", "TI", "VA"], phases,
                     {v.X("MO"): XS[1:-1], v.T: TS, v.P: 101325, v.N: 1}, calc_opts={"pdens": 500})
    ph = eq.Phase.values.squeeze()  # (T, X, vertex)
    npf = eq.NP.values.squeeze()
    out = {}
    for it in range(len(TS)):
        for ix in range(len(XS) - 2):
            names = tuple(sorted(p for p, f in zip(ph[it, ix], npf[it, ix]) if p and f > 1e-4))
            out[(TS[it], XS[ix + 1])] = names
    return out


def features(m):
    xs = XS[1:-1]
    res = {}
    for x in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
        x = xs[np.argmin(abs(xs - x))]
        liq = [T for T in TS if "LIQUID" in m[(T, x)]]
        only = [T for T in TS if m[(T, x)] == ("LIQUID",)]
        res[f"TL_{x:.1f}"] = min(only) if only else np.nan   # lowest T of single liquid
        res[f"TS_{x:.1f}"] = min(liq) if liq else np.nan     # lowest T with liquid
    for x in [0.02, 0.04, 0.06, 0.1, 0.14, 0.2]:
        x = xs[np.argmin(abs(xs - x))]
        single = [T for T in TS if m[(T, x)] == ("BCC_A2",)]
        # beta transus: lowest T above which the alloy stays single bcc up to the solidus
        tr = np.nan
        for T in sorted(single):
            if all(m[(T2, x)] == ("BCC_A2",) for T2 in TS if T <= T2 < (min([t for t in TS if "LIQUID" in m[(t, x)]] or [3000]))):
                tr = T
                break
        res[f"Tbeta_{x:.2f}"] = tr
    gap = [T for (T, x), n in m.items() if n.count("BCC_A2") >= 2]
    res["T_gap_max"] = max(gap) if gap else np.nan
    res["phases_900K"] = " | ".join(sorted({"+".join(n) for (T, x), n in m.items() if T == 900}))
    return res


def main(sgte_dir, out, extra):
    os.makedirs(out, exist_ok=True)
    files = sorted(glob.glob(os.path.join(sgte_dir, "MoTi-*.tdb"))) + extra
    rows, hrows = [], []
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0]
        db = Database(f)
        h = hmix_bcc(db, DFT.x_Mo.to_numpy())
        err = h - DFT.dH.to_numpy()
        hrows += [{"tdb": name, "x_Mo": x, "source": s, "dH_DFT": d, "dH_CALPHAD": round(c, 2)}
                  for x, s, d, c in zip(DFT.x_Mo, DFT.source, DFT.dH, h)]
        r = {"tdb": name, "rms_vs_DFT_kJ": round(float(np.sqrt(np.mean(err ** 2))), 2),
             "dH_x0.5_300K": round(float(hmix_bcc(db, np.array([0.5]))[0]), 2)}
        m = phase_map(db)
        pd.DataFrame([{"T": T, "x_Mo": x, "phases": "+".join(n)} for (T, x), n in m.items()]).to_csv(
            os.path.join(out, f"map_{name}.csv"), index=False)
        r.update(features(m))
        rows.append(r)
        print(r, flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(out, "survey_features.csv"), index=False)
    pd.DataFrame(hrows).to_csv(os.path.join(out, "survey_hmix.csv"), index=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
