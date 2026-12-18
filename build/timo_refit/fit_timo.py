"""
Refit of the Mo-Ti binary of RHEA9 (bcc, liquid and hcp interactions) to

  1. DFT bcc enthalpies of mixing (ML_RHEAs SQS, PBEsol; Marker et al. 2018, PBE), and
  2. the consensus phase diagram of the eight Mo-Ti assessments in the SGTE collection:
     liquidus and solidus at x(Mo) = 0.1-0.9 and the beta transus at x(Mo) = 0.02-0.14.
     Target = median of the assessments, uncertainty = max(15 K, their standard deviation).
     These boundaries are where the assessments, all fitted to experiment, agree. The
     disputed region (a bcc miscibility gap / monotectoid below about 1100 K, Terauchi et al.
     1977, in only two assessments) is left to DFT, which gives negative bcc mixing;
  3. the alpha solvus (Mo in hcp Ti at 800, 900, 1000 K), median of six assessments.

Unaries are the SGTE ones of the Saunders dataset (identical in RHEA9). The resulting phase
diagram is reported from the lower convex hull of G(x) of LIQUID, BCC_A2 and HCP_A3 on a fine
grid, and checked independently with pycalphad equilibrium (survey.py on MoTi-26fit.tdb).

Phase-boundary residuals are driving forces (as in ESPEI): at each target point the phase at
the target composition must be exactly in equilibrium with the competing phase. They are
scaled to kelvin by a typical transformation entropy (8 J/mol/K melting, 4 J/mol/K hcp/bcc).

Parameters (J/mol): L(BCC,0) = a0 + b0*T, L(BCC,1) = a1, L(LIQ,0) = c0 + d0*T, L(LIQ,1) = c1,
L(HCP,0) = e0 + f0*T. Temperature coefficients are penalised (prior sigma 5 J/mol/K).

Variants (environment TIMO_VARIANT): A all DFT points, no bounds; B (default, used) as A with
L(HCP,0) >= 0 at 0 K; C only DFT points with x(Mo) >= 0.25 (where 0 K bcc is mechanically
stable). All three give the same parameters within their standard errors.

    TIMO_VARIANT=B python fit_timo.py SAUNDERS_TDB survey/survey_features.csv fits/fit_B.json
"""
import json
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate
from scipy.optimize import least_squares

R = 8.314462618
X = np.linspace(1e-6, 1 - 1e-6, 801)
DFT = pd.DataFrame({  # kJ/mol-atom, relative to bcc Mo and bcc Ti
    "x": [0.125, 0.1875, 0.25, 0.375, 0.5, 0.25, 0.5, 0.75],
    "dH": [-3.39, -4.79, -5.54, -6.85, -9.41, -4.35, -7.31, -7.00],
    "src": ["ML_RHEAs"] * 5 + ["Marker2018"] * 3})
SIG_DFT = 1.5        # kJ/mol: SQS scatter and the spread between the two DFT sets
SIG_TCOEF = 5.0      # J/mol/K prior on the temperature coefficients
PHASES = {"LIQUID": ("LIQUID", None), "BCC_A2": ("BCC_A2", 3.0), "HCP_A3": ("HCP_A3", 0.5)}
NAMES = ["a0", "b0", "a1", "c0", "d0", "c1", "e0", "f0"]
START = {"a0": 2000, "b0": 0, "a1": -2000, "c0": -9000, "d0": 2, "c1": 0, "e0": 22760, "f0": -6}  # Saunders 1998


def unaries(tdb, T):
    """G of pure Mo and Ti in each phase (J/mol of formula unit with one metal atom)."""
    db = Database(tdb)
    out = {}
    for ph in PHASES:
        g = []
        for el in ("MO", "TI"):
            r = calculate(db, [el, "VA"], ph, T=T, P=101325, N=1, output="GM")
            g.append(r.GM.values.squeeze().reshape(len(T), -1)[:, 0])
        out[ph] = np.array(g).T  # (nT, 2)
    return out


def gibbs(p, T, G0, xg=None):
    """G(x) per mole of atoms for each phase on the grid X (or xg), shape (nT, nX) per phase."""
    x = (X if xg is None else np.asarray(xg))[None, :]
    t = T[:, None]
    ideal = R * t * (x * np.log(x) + (1 - x) * np.log(1 - x))
    d = x - (1 - x)  # x_Mo - x_Ti (constituents sorted MO, TI)
    L = {"BCC_A2": (p["a0"] + p["b0"] * t) + p["a1"] * d,
         "LIQUID": (p["c0"] + p["d0"] * t) + p["c1"] * d,
         "HCP_A3": (p["e0"] + p["f0"] * t)}
    return {ph: x * G0[ph][:, :1] + (1 - x) * G0[ph][:, 1:] + ideal + x * (1 - x) * L[ph] for ph in PHASES}


def lower_hull(y):
    """Indices of the lower convex hull of points (X, y)."""
    h = []
    for i in range(len(X)):
        while len(h) >= 2:
            i1, i2 = h[-2], h[-1]
            if (X[i2] - X[i1]) * (y[i] - y[i1]) - (y[i2] - y[i1]) * (X[i] - X[i1]) <= 0:
                h.pop()
            else:
                break
        h.append(i)
    return h


def diagram(p, T, G0):
    """For each T: list of (phase, x_lo, x_hi) single-phase stretches of the hull."""
    G = gibbs(p, T, G0)
    names = list(PHASES)
    stack = np.stack([G[n] for n in names])  # (ph, nT, nX)
    best = stack.argmin(axis=0)
    gmin = stack.min(axis=0)
    res = []
    for it in range(len(T)):
        h = lower_hull(gmin[it])
        segs = []
        for a, b in zip(h[:-1], h[1:]):
            pa, pb = best[it, a], best[it, b]
            if b - a == 1 and pa == pb:  # adjacent grid points of one phase: single-phase
                if segs and segs[-1][0] == names[pa] and segs[-1][2] == X[a]:
                    segs[-1][2] = X[b]
                else:
                    segs.append([names[pa], X[a], X[b]])
        res.append(segs)
    return res


def phase_at(segs, x):
    for n, lo, hi in segs:
        if lo - 1e-9 <= x <= hi + 1e-9:
            return n
    return None  # two-phase


def boundaries(p, T, G0, xs_l, xs_b):
    d = diagram(p, T, G0)
    ph = {x: [phase_at(s, x) for s in d] for x in set(xs_l) | set(xs_b)}
    out = {}
    for x in xs_l:
        seq = ph[x]
        liq_single = [T[i] for i, n in enumerate(seq) if n == "LIQUID"]
        bcc_single = [T[i] for i, n in enumerate(seq) if n == "BCC_A2"]
        tl = min(liq_single) if liq_single else T[-1]
        below = [t for t in bcc_single if t < tl]
        out[f"TL_{x:.1f}"] = tl
        out[f"TS_{x:.1f}"] = max(below) if below else np.nan
    for x in xs_b:
        seq = ph[x]
        # beta transus: lowest T from which the alloy stays single bcc up to the solidus
        tr = np.nan
        idx = [i for i, n in enumerate(seq) if n == "BCC_A2"]
        if idx:
            top = max(idx)
            i = top
            while i > 0 and seq[i - 1] == "BCC_A2":
                i -= 1
            tr = T[i]
        out[f"Tbeta_{x:.2f}"] = tr
    return out


# phase pairs for each boundary type: (phase at the target composition, competing phase, entropy scale J/mol/K)
PAIRS = {"TL": ("LIQUID", "BCC_A2", 8.0), "TS": ("BCC_A2", "LIQUID", 8.0), "Tbeta": ("BCC_A2", "HCP_A3", 4.0),
         "Talpha": ("HCP_A3", "BCC_A2", 4.0)}
# alpha solvus (x(Mo) in hcp at the alpha/alpha+beta boundary): median of the six assessments
# with a sensible alpha phase (16Yan, 18Hu, 23Dac, 96Shi, 98Sau, 99Chu; 93Jin and 20Jia excluded)
ALPHA = [(800.0, 0.0017), (900.0, 0.0031), (1000.0, 0.0037)]
SIG_ALPHA_K = 30.0


def driving_force(p, T, G0, i, kind, x0):
    """ESPEI-style residual: the phase P of composition x0 at the target temperature T[i]
    should be exactly in equilibrium with phase Q. Returns min_x [G_Q(x) - tangent_P(x0)(x)]
    in J/mol: zero on the boundary, continuous in the parameters."""
    P, Q, _ = PAIRS[kind]
    g0 = {k: v[i:i + 1] for k, v in G0.items()}
    G = gibbs(p, T[i:i + 1], g0)
    h = 1e-6
    gl, gc, gr = gibbs(p, T[i:i + 1], g0, [x0 - h, x0, x0 + h])[P][0]
    tangent = gc + (gr - gl) / (2 * h) * (X - x0)
    return float(np.min(G[Q][0] - tangent))


def hmix_bcc(p, x):
    return x * (1 - x) * (p["a0"] + p["a1"] * (2 * x - 1)) / 1e3


def main(tdb, survey_csv, out_json):
    import os
    variant = os.environ.get("TIMO_VARIANT", "B")
    dft = DFT if variant != "C" else DFT[DFT.x >= 0.25]
    sv = pd.read_csv(survey_csv).set_index("tdb")
    cols = [c for c in sv.columns if c.startswith(("TL_", "TS_"))] + \
           [c for c in sv.columns if c.startswith("Tbeta_") and float(c.split("_")[1]) <= 0.14]
    target = sv[cols].median()
    sigma = np.maximum(15.0, sv[cols].std())
    xs_l = sorted({float(c.split("_")[1]) for c in cols if c[:2] in ("TL", "TS")})
    xs_b = sorted({float(c.split("_")[1]) for c in cols if c.startswith("Tbeta")})
    T = np.arange(700, 3000.1, 3.0)          # for the hull check of the result
    G0 = unaries(tdb, T)
    tgt = [(c.split("_")[0], float(c.split("_")[1]), float(target[c]), float(sigma[c])) for c in cols]
    tgt += [("Talpha", x, t, SIG_ALPHA_K) for t, x in ALPHA]
    Tt = np.array([t for _, _, t, _ in tgt])
    G0t = unaries(tdb, Tt)

    def resid(vec):
        p = dict(zip(NAMES, vec))
        r = list((hmix_bcc(p, dft.x.to_numpy()) - dft.dH.to_numpy()) / SIG_DFT)
        for i, (kind, x0, t, sg) in enumerate(tgt):
            r.append(driving_force(p, Tt, G0t, i, kind, x0) / (PAIRS[kind][2] * sg))
        r += [p["b0"] / SIG_TCOEF, p["d0"] / SIG_TCOEF, p["f0"] / SIG_TCOEF]
        return np.array(r)

    x0 = np.array([START[n] for n in NAMES], float)
    scale = np.array([5000, 5, 5000, 5000, 5, 5000, 5000, 5], float)
    lo = np.full(len(NAMES), -np.inf)
    if variant == "B":
        lo[NAMES.index("e0")] = 0.0   # hcp Mo-Ti repulsive, as in every assessment
    x0[NAMES.index("e0")] = max(x0[NAMES.index("e0")], 1.0)
    fit = least_squares(lambda u: resid(u * scale), x0 / scale, bounds=(lo / scale, np.inf), method="trf",
                        max_nfev=2000)
    fit.x = fit.x * scale
    fit.jac = fit.jac / scale
    p = dict(zip(NAMES, fit.x))
    b = boundaries(p, T, G0, xs_l, xs_b)
    J = fit.jac
    try:
        cov = np.linalg.inv(J.T @ J)
        se = dict(zip(NAMES, np.sqrt(np.diag(cov))))
    except np.linalg.LinAlgError:
        se = {}
    saund = boundaries(START, T, G0, xs_l, xs_b)
    report = {"variant": variant, "parameters": {k: round(v, 2) for k, v in p.items()},
              "std_errors": {k: round(v, 2) for k, v in se.items()},
              "cost": float(fit.cost), "nfev": int(fit.nfev),
              "dft": [{"x": x, "src": s, "dH_DFT": d, "dH_fit": round(float(hmix_bcc(p, np.array([x]))[0]), 2),
                       "dH_Saunders": round(float(hmix_bcc(START, np.array([x]))[0]), 2)}
                      for x, s, d in zip(DFT.x, DFT.src, DFT.dH)],
              "boundaries": [{"quantity": c, "target": float(target[c]), "sigma": round(float(sigma[c]), 1),
                              "fit": float(b[c]), "Saunders_hull": float(saund[c])} for c in cols],
              "alpha_driving_force_J": [{"T": t, "x_alpha": x, "fit": round(driving_force(p, np.array([t]), unaries(tdb, np.array([t])), 0, "Talpha", x), 1)}
                                        for t, x in ALPHA]}
    json.dump(report, open(out_json, "w"), indent=1)
    print(json.dumps(report["parameters"]), "\nstd errors", json.dumps(report["std_errors"]))
    print(pd.DataFrame(report["dft"]).to_string(index=False))
    print(pd.DataFrame(report["boundaries"]).to_string(index=False))
    print(pd.DataFrame(report["alpha_driving_force_J"]).to_string(index=False))
    r = np.array([d["dH_fit"] - d["dH_DFT"] for d in report["dft"]])
    print("variant", variant, "DFT rms %.2f kJ/mol" % np.sqrt(np.mean(r ** 2)),
          "boundary rms %.1f K" % np.sqrt(np.mean([(d["fit"] - d["target"]) ** 2 for d in report["boundaries"]])))


if __name__ == "__main__":
    main(*sys.argv[1:4])
