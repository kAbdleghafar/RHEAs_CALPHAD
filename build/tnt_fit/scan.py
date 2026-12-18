"""
Scan the bcc Nb-Ta-Ti ternary on the RHEA9 binaries against the phase equilibria.

  823 K (Na & Warnes 2001, na2001_823K.csv): bcc phase-boundary points. Along the ray from Ti
      through each point (fixed Nb:Ta) the s = 1 - x_Ti at which hcp appears is found by
      bisection; residual ds = s_model - s_data.
  bcc miscibility gap: grid (step 0.025) at 823, 1073, 1273 K.
Variants: composition-independent L0 values, and Marker et al.'s Muggianu form
(v_NB -136603.3 + v_TA -136602.7).
HfNbTaTiZr (single bcc at 1473 K) is scored separately with calphad_screen.py (see README).

Usage: python scan.py OUT_DIR [L0 ...]
"""
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import equilibrium, variables as v

from common import COMPS, NA, PHASES, bcc_boundary_s, db

MARKER = dict(L0=-136603.3, L1=-136602.7)


def gap_scan(dbf, T, step=0.025):
    g = np.round(np.arange(step, 1.0, step), 4)
    eq = equilibrium(dbf, COMPS, PHASES, {v.T: T, v.P: 101325, v.N: 1, v.X("NB"): g, v.X("TA"): g},
                     calc_opts={"pdens": 500})
    ph, npf, X = eq.Phase.values.squeeze(), eq.NP.values.squeeze(), eq.X.values.squeeze()
    n = 0
    for i, xn in enumerate(g):
        for j, xt in enumerate(g):
            if xn + xt >= 1:
                continue
            xs = [X[i, j, k] for k in range(ph.shape[-1]) if ph[i, j, k] == "BCC_A2" and npf[i, j, k] > 1e-4]
            if len(xs) >= 2 and np.abs(xs[0] - xs[1]).max() > 0.02:
                n += 1
    return n


def score(tag, kw, solv):
    dbf = db(**kw)
    na = pd.read_csv(NA, comment="#")
    res = []
    for _, r in na.iterrows():
        s = r.x_Nb + r.x_Ta
        ss = bcc_boundary_s(dbf, r.T_K, r.x_Nb / s)
        res.append(ss - s)
        solv.append({"variant": tag, "x_Nb": r.x_Nb, "x_Ta": r.x_Ta, "s_data": round(s, 4), "s_model": round(ss, 4),
                     "ds": round(ss - s, 4)})
    out = {"variant": tag, "ds_mean": round(float(np.mean(res)), 4), "ds_rms": round(float(np.sqrt(np.mean(np.square(res)))), 4)}
    for T in (823, 1073, 1273):
        out[f"gap_points_{T}K"] = gap_scan(dbf, T)
    return out


def main(out, L0s):
    os.makedirs(out, exist_ok=True)
    rows, solv = [], []
    variants = [("Marker (v_Nb, v_Ta)", MARKER)] + [(f"L0={t:+.0f}", dict(L0=t)) for t in L0s]
    for tag, kw in variants:
        s = score(tag, kw, solv)
        print(s, flush=True)
        rows.append(s)
    pd.DataFrame(rows).to_csv(os.path.join(out, "scan.csv"), index=False)
    pd.DataFrame(solv).to_csv(os.path.join(out, "scan_boundary_823K.csv"), index=False)


if __name__ == "__main__":
    main(sys.argv[1], [float(t) for t in sys.argv[2:]] or [-100000, -50000, 0, 20000, 40000, 60000, 100000])
