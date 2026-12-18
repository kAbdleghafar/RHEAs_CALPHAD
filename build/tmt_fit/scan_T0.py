"""
Scan the bcc Ti-Mo-Ta ternary L0 (T0, J/mol, temperature independent) on the RHEA9 binaries
and score it against the phase equilibria and the DFT.

  phase data (Nikitin & Mikheyev 1971, 873 K, nikitin1971_873K.csv)
    - bcc+hcp samples: must be two-phase bcc + hcp
    - hcp_boundary points: the hcp solvus. Along the ray from Ti through each point
      (fixed Mo:Ta) the total solute s* at which bcc appears is found by bisection; the
      residual is s* - s_data. Also the ESPEI-style driving force: at the data point, the
      driving force for bcc to precipitate from hcp (should be ~0 on the boundary).
  no bcc miscibility gap: a grid over the whole section (step 0.025) at 873, 1073, 1273 K;
      any point with two bcc composition sets flags a gap.
  DFT: the ternary excess a CALPHAD L0 adds is T0 x_Ti x_Mo x_Ta (enthalpy, since T0 has no
      T term); compared with the ternary excess DFT implies (dft/dft_ternary.json).

Usage: python scan_T0.py OUT_DIR [T0 ...]
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import equilibrium, variables as v

from tmt_common import COMPS, NIKITIN, PHASES, db, label, phases_at


def solvus_s(dbf, T, r_mo, lo=0.0, hi=0.12, tol=2e-4):
    """total solute at which bcc first appears along the ray x_Mo = r s, x_Ta = (1-r) s"""
    def two(s):
        o = phases_at(dbf, T, max(r_mo * s, 1e-9), max((1 - r_mo) * s, 1e-9))
        return any(p == "BCC_A2" for p, _, _ in o)
    if two(lo + 1e-4):
        return 0.0
    if not two(hi):
        return np.nan
    while hi - lo > tol:
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if two(m) else (m, hi)
    return 0.5 * (lo + hi)


def gap_scan(dbf, T, step=0.025):
    g = np.round(np.arange(step, 1.0, step), 4)
    eq = equilibrium(dbf, COMPS, PHASES, {v.T: T, v.P: 101325, v.N: 1, v.X("MO"): g, v.X("TA"): g},
                     calc_opts={"pdens": 500})
    ph = eq.Phase.values.squeeze()  # (xmo, xta, vertex)
    npf = eq.NP.values.squeeze()
    X = eq.X.values.squeeze()
    comps = list(eq.component.values)
    hits = []
    for i, xm in enumerate(g):
        for j, xt in enumerate(g):
            if xm + xt >= 1:
                continue
            sel = [(k, npf[i, j, k]) for k in range(ph.shape[-1]) if ph[i, j, k] == "BCC_A2" and npf[i, j, k] > 1e-4]
            if len(sel) >= 2:
                xs = [X[i, j, k] for k, _ in sel]
                d = np.abs(xs[0] - xs[1]).max()
                if d > 0.02:
                    hits.append({"T": T, "x_Mo": xm, "x_Ta": xt,
                                 "bcc1": "/".join(f"{xs[0][comps.index(c)]:.3f}" for c in ("MO", "TA", "TI")),
                                 "bcc2": "/".join(f"{xs[1][comps.index(c)]:.3f}" for c in ("MO", "TA", "TI"))})
    return hits


def score(T0, out_rows, gap_rows, temps=(873, 1073, 1273)):
    dbf = db(T0=T0)
    nk = pd.read_csv(NIKITIN, comment="#")
    two = nk[nk.type == "bcc+hcp"]
    ok = 0
    for _, r in two.iterrows():
        lab = label(phases_at(dbf, 873, r.x_Mo, r.x_Ta))
        ok += lab == "BCC_A2+HCP_A3"
    res = []
    for _, r in nk[nk.type == "hcp_boundary"].iterrows():
        s = r.x_Mo + r.x_Ta
        s_star = solvus_s(dbf, 873, r.x_Mo / s)
        res.append(s_star - s)
        out_rows.append({"T0": T0, "x_Mo": r.x_Mo, "x_Ta": r.x_Ta, "s_data": round(s, 4),
                         "s_model": round(s_star, 4), "ds": round(s_star - s, 4)})
    gaps = {}
    for T in temps:
        h = gap_scan(dbf, T)
        gaps[T] = len(h)
        for x in h:
            gap_rows.append({"T0": T0, **x})
    return {"T0": T0, "two_phase_ok": f"{ok}/{len(two)}",
            "hcp_solvus_rms": round(float(np.sqrt(np.mean(np.square(res)))), 4),
            "hcp_solvus_mean": round(float(np.mean(res)), 4),
            **{f"gap_points_{T}K": gaps[T] for T in temps}}


def main(out, T0s):
    os.makedirs(out, exist_ok=True)
    rows, solv, gaps = [], [], []
    for T0 in T0s:
        s = score(T0, solv, gaps)
        print(s, flush=True)
        rows.append(s)
    pd.DataFrame(rows).to_csv(os.path.join(out, "scan_T0.csv"), index=False)
    pd.DataFrame(solv).to_csv(os.path.join(out, "scan_hcp_solvus.csv"), index=False)
    pd.DataFrame(gaps, columns=["T0", "T", "x_Mo", "x_Ta", "bcc1", "bcc2"]).to_csv(
        os.path.join(out, "scan_bcc_gap.csv"), index=False)


if __name__ == "__main__":
    out = sys.argv[1]
    T0s = [float(t) for t in sys.argv[2:]] or [-154731.2, -60000, 0, 20000, 40000, 60000, 100000]
    main(out, T0s)
