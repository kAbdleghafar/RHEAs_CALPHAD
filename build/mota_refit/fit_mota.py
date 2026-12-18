"""
Refit of the Mo-Ta binary of RHEA9 (bcc and liquid interactions) to

  1. DFT bcc enthalpies of mixing of random (SQS) alloys: the four binary Mo-Ta cells of
     ML_RHEAs (PBEsol, 32 atoms) and Marker et al. 2018 (PBE, x = 0.5);
  2. the bcc excess Gibbs energy at 1200 K at x(Ta) = 0.25, 0.5, 0.75: median of the three
     assessments with a temperature-dependent bcc interaction (Xiong 2004, Rajkumar 2020,
     Zhang 2022). They agree to within 0.6 kJ/mol at x = 0.5 and stand in for the EMF data at
     1200 K (Singhal and Worrell 1972), which we could not obtain;
  3. the consensus liquidus and solidus: median of the six Mo-Ta assessments at x(Ta) =
     0.1..0.9, uncertainty max(15 K, their standard deviation), as driving-force residuals.

Parameters (J/mol): L(BCC,0) = a0 + b0*T, L(BCC,1) = a1, L(LIQ,0) = c0 + d0*T, L(LIQ,1) = c1,
with the sign convention of the TDB (L1 multiplies x_Mo - x_Ta). Temperature coefficients
have a prior of sigma 5 J/mol/K (excess entropy of at most about 1.3 J/mol/K at x = 0.5).

Variants (MOTA_VARIANT):
  A (default) both DFT sets, sigma 2.5 kJ/mol (their difference at x = 0.5 is 4.7 kJ/mol);
  B ML_RHEAs PBEsol only, sigma 1.5;  C Marker PBE only, sigma 1.5;
  D no DFT (thermochemistry at 1200 K and the phase diagram only).

    MOTA_VARIANT=A python fit_mota.py UNARY_TDB survey/survey_features.csv fits/fit_A.json
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate
from scipy.optimize import least_squares

R = 8.314462618
X = np.linspace(1e-6, 1 - 1e-6, 1201)          # x(Ta)
DFT = pd.DataFrame({"x": [0.25, 0.5, 0.625, 0.75, 0.5], "dH": [-9.57, -10.93, -9.17, -6.78, -15.64],
                    "src": ["ML_RHEAs"] * 4 + ["Marker2018"]})
GEX1200_FROM = ["MoTa-04Xio", "MoTa-20Raj", "MoTa-22Zha"]
SIG_GEX = 1.0        # kJ/mol
SIG_TCOEF = 5.0      # J/mol/K
PHASES = ("LIQUID", "BCC_A2")
NAMES = ["a0", "b0", "a1", "c0", "d0", "c1"]
START = {"a0": -76019, "b0": 2.7, "a1": -18025, "c0": -79019, "d0": 2.7, "c1": -18025}  # ~Turchi 2005


def unaries(tdb, T):
    db = Database(tdb)
    out = {}
    for ph in PHASES:
        g = []
        for el in ("MO", "TA"):
            r = calculate(db, [el, "VA"], ph, T=T, P=101325, N=1, output="GM")
            g.append(r.GM.values.squeeze().reshape(len(T), -1)[:, 0])
        out[ph] = np.array(g).T
    return out


def L(p, ph, t, x):
    d = (1 - x) - x  # x_Mo - x_Ta
    if ph == "BCC_A2":
        return p["a0"] + p["b0"] * t + p["a1"] * d
    return p["c0"] + p["d0"] * t + p["c1"] * d


def gibbs(p, T, G0, xg=None):
    x = (X if xg is None else np.asarray(xg))[None, :]
    t = np.asarray(T)[:, None]
    ideal = R * t * (x * np.log(x) + (1 - x) * np.log(1 - x))
    return {ph: (1 - x) * G0[ph][:, :1] + x * G0[ph][:, 1:] + ideal + x * (1 - x) * L(p, ph, t, x) for ph in PHASES}


def hmix_bcc(p, x):
    x = np.asarray(x)
    return x * (1 - x) * (p["a0"] + p["a1"] * (1 - 2 * x)) / 1e3


def gex_bcc(p, T, x):
    x = np.asarray(x)
    return x * (1 - x) * L(p, "BCC_A2", T, x) / 1e3


PAIRS = {"TL": ("LIQUID", "BCC_A2", 8.0), "TS": ("BCC_A2", "LIQUID", 8.0)}


def driving_force(p, T, G0, i, kind, x0):
    """ESPEI-style: phase P at x0 and T[i] must be exactly in equilibrium with phase Q."""
    P, Q, _ = PAIRS[kind]
    g0 = {k: v[i:i + 1] for k, v in G0.items()}
    G = gibbs(p, T[i:i + 1], g0)
    h = 1e-6
    gl, gc, gr = gibbs(p, T[i:i + 1], g0, [x0 - h, x0, x0 + h])[P][0]
    tangent = gc + (gr - gl) / (2 * h) * (X - x0)
    return float(np.min(G[Q][0] - tangent))


def lens(p, G0T, T):
    """Liquidus/solidus (K) at x = 0.1..0.9 from the lower hull of the two phases."""
    G = gibbs(p, T, G0T)
    sol, liq = {}, {}
    for it in range(len(T)):
        xs = np.concatenate([X, X]); gs = np.concatenate([G["BCC_A2"][it], G["LIQUID"][it]])
        lab = np.r_[np.zeros(len(X)), np.ones(len(X))]
        o = np.lexsort((gs, xs)); xs, gs, lab = xs[o], gs[o], lab[o]
        h = []
        for i in range(len(xs)):
            while len(h) >= 2 and (xs[h[-1]] - xs[h[-2]]) * (gs[i] - gs[h[-2]]) - (gs[h[-1]] - gs[h[-2]]) * (xs[i] - xs[h[-2]]) <= 0:
                h.pop()
            h.append(i)
        for a, b in zip(h[:-1], h[1:]):
            if lab[a] != lab[b] and xs[b] - xs[a] > 2 * (X[1] - X[0]):
                sol[T[it]], liq[T[it]] = (xs[a], xs[b]) if lab[a] == 0 else (xs[b], xs[a])
    out = {}
    for x in np.round(np.arange(0.1, 0.91, 0.1), 1):
        tl = [t for t in sorted(liq) if liq[t] <= x]
        ts = [t for t in sorted(sol) if sol[t] <= x]
        out[f"TL_{x:.1f}"] = max(tl) if tl else np.nan
        out[f"TS_{x:.1f}"] = max(ts) if ts else np.nan
    return out


def main(tdb, survey_csv, out_json):
    variant = os.environ.get("MOTA_VARIANT", "A")
    dft, sig_dft = {"A": (DFT, 2.5), "B": (DFT[DFT.src == "ML_RHEAs"], 1.5),
                    "C": (DFT[DFT.src == "Marker2018"], 1.5), "D": (DFT.iloc[:0], 1.0)}[variant]
    sv = pd.read_csv(survey_csv).set_index("tdb")
    cols = [c for c in sv.columns if c.startswith(("TL_", "TS_"))]
    target = sv[cols].median()
    sigma = np.maximum(15.0, sv[cols].std())
    gex_cols = [c for c in sv.columns if c.startswith("Gex1200_")]
    gex_t = sv.loc[GEX1200_FROM, gex_cols].median()
    tgt = [(c.split("_")[0], float(c.split("_")[1]), float(target[c]), float(sigma[c])) for c in cols]
    Tt = np.array([t for _, _, t, _ in tgt])
    G0t = unaries(tdb, Tt)

    def resid(vec):
        p = dict(zip(NAMES, vec))
        r = list((hmix_bcc(p, dft.x.to_numpy()) - dft.dH.to_numpy()) / sig_dft)
        r += [(gex_bcc(p, 1200.0, float(c.split("_")[1])) - gex_t[c]) / SIG_GEX for c in gex_cols]
        for i, (kind, x0, t, sg) in enumerate(tgt):
            r.append(driving_force(p, Tt, G0t, i, kind, x0) / (PAIRS[kind][2] * sg))
        r += [p["b0"] / SIG_TCOEF, p["d0"] / SIG_TCOEF]
        return np.array(r)

    scale = np.array([5000, 5, 5000, 5000, 5, 5000], float)
    x0 = np.array([START[n] for n in NAMES], float)
    fit = least_squares(lambda u: resid(u * scale), x0 / scale, method="trf", max_nfev=3000)
    p = dict(zip(NAMES, fit.x * scale))
    J = fit.jac / scale
    try:
        se = dict(zip(NAMES, np.sqrt(np.diag(np.linalg.inv(J.T @ J)))))
    except np.linalg.LinAlgError:
        se = {}
    T = np.arange(2850, 3320, 1.0)
    b = lens(p, unaries(tdb, T), T)
    report = {"variant": variant, "parameters": {k: round(v, 2) for k, v in p.items()},
              "std_errors": {k: round(v, 2) for k, v in se.items()}, "cost": float(fit.cost),
              "dft": [{"x_Ta": x, "src": s, "dH_DFT": d, "dH_fit": round(float(hmix_bcc(p, x)), 2),
                       "used": bool(((dft.x == x) & (dft.src == s)).any())} for x, s, d in zip(DFT.x, DFT.src, DFT.dH)],
              "gex_1200K": [{"x_Ta": float(c.split("_")[1]), "target": round(float(gex_t[c]), 2),
                             "fit": round(float(gex_bcc(p, 1200.0, float(c.split("_")[1]))), 2)} for c in gex_cols],
              "gex_0.5": {f"{t}K": round(float(gex_bcc(p, t, 0.5)), 2) for t in (1200, 1500, 1800, 2100)},
              "boundaries": [{"quantity": c, "target": float(target[c]), "sigma": round(float(sigma[c]), 1),
                              "fit": float(b[c])} for c in cols]}
    json.dump(report, open(out_json, "w"), indent=1)
    print("variant", variant, json.dumps(report["parameters"]), "\nstd errors", json.dumps(report["std_errors"]))
    print(pd.DataFrame(report["dft"]).to_string(index=False))
    print(pd.DataFrame(report["gex_1200K"]).to_string(index=False), "\nGex(0.5)", report["gex_0.5"])
    print(pd.DataFrame(report["boundaries"]).to_string(index=False))
    used = [d for d in report["dft"] if d["used"]]
    if used:
        print("DFT rms %.2f kJ/mol" % np.sqrt(np.mean([(d["dH_fit"] - d["dH_DFT"]) ** 2 for d in used])))
    print("boundary rms %.1f K" % np.sqrt(np.nanmean([(d["fit"] - d["target"]) ** 2 for d in report["boundaries"]])))


if __name__ == "__main__":
    main(*sys.argv[1:4])
