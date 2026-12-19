"""
Can the Nikitin (1971) hcp solvus at 873 K be reproduced, and by which parameter?

    python ternary_check.py OUT_DIR

Variants on RHEA9 (bcc Ti-Mo-Ta ternary +20 kJ/mol kept as adopted):
  dL  : a constant added to L(HCP_A3,MO,TI;0)   (the Ti-Mo hcp binary)
  L3  : L(HCP_A3,MO,TA,TI;0), constant          (an hcp ternary)
For each: binary alpha solvus of Mo at 873 K, maximum over 773-1073 K, beta transus of Ti-2/5Mo,
and the ternary hcp solvus along the ray from Ti through each Nikitin point (bisection on the
total solute at which bcc appears).
"""
import os
import re
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
NIK = os.path.join(HERE, "..", "tmt_fit", "nikitin1971_873K.csv")
PH = ["BCC_A2", "HCP_A3", "LIQUID"]
T = 873.0


def make_db(dL=0.0, L3=0.0):
    txt = open(TDB).read()
    m = re.search(r"PARAMETER L\(HCP_A3,MO,TI:VA;0\) 0.01 ([-+0-9.]+)([-+][0-9.]+\*T);", txt)
    a = float(m.group(1)) + dL
    txt = txt.replace(m.group(0), f"PARAMETER L(HCP_A3,MO,TI:VA;0) 0.01 {a:+.2f}{m.group(2)};")
    if L3:
        txt += f"PARAMETER L(HCP_A3,MO,TA,TI:VA;0) 298.15 {L3:+.1f}; 6000 N !\n"
    return Database(txt)


def has_bcc(db, xmo, xta, T=T):
    conds = {v.T: T, v.P: 101325, v.N: 1, v.X("MO"): max(xmo, 1e-9)}
    comps = ["TI", "MO", "VA"]
    if xta is not None:
        conds[v.X("TA")] = max(xta, 1e-9)
        comps = ["TI", "MO", "TA", "VA"]
    eq = equilibrium(db, comps, PH, conds, calc_opts={"pdens": 500})
    ph = eq.Phase.values.squeeze()
    npf = eq.NP.values.squeeze()
    return any(p == "BCC_A2" and f > 1e-6 for p, f in zip(ph, npf))


def bisect(f, lo, hi, tol=1e-4):
    if f(lo):
        return lo
    if not f(hi):
        return np.nan
    while hi - lo > tol:
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if f(m) else (m, hi)
    return 0.5 * (lo + hi)


def binary_solvus(db, T):
    eq = equilibrium(db, ["TI", "MO", "VA"], PH, {v.T: T, v.P: 101325, v.N: 1, v.X("MO"): 0.05},
                     calc_opts={"pdens": 2000})
    ph = eq.Phase.values.squeeze()
    x = eq.X.sel(component="MO").values.squeeze()
    s = [x[i] for i, p in enumerate(ph) if p == "HCP_A3"]
    return float(s[0]) if s and "BCC_A2" in ph else np.nan


def beta_transus(db, x):
    """lowest T of single bcc in Ti-xMo"""
    def single(Tk):
        eq = equilibrium(db, ["TI", "MO", "VA"], PH, {v.T: Tk, v.P: 101325, v.N: 1, v.X("MO"): x})
        ph = [p for p, f in zip(eq.Phase.values.squeeze(), eq.NP.values.squeeze()) if p and f > 1e-6]
        return ph == ["BCC_A2"]
    lo, hi = 600.0, 1160.0
    while hi - lo > 1:
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if single(m) else (m, hi)
    return 0.5 * (lo + hi)


def main(out):
    os.makedirs(out, exist_ok=True)
    nk = pd.read_csv(NIK, comment="#")
    pts = nk[nk.type == "hcp_boundary"]
    variants = [("RHEA9", 0, 0)]
    variants += [(f"dL={d/1e3:+.0f}k", d, 0) for d in (-3000, -6000, -9000, -12000)]
    variants += [(f"L3={l/1e3:+.0f}k", 0, l) for l in (-100000, -300000, -1000000)]
    rows, summ = [], []
    for name, dL, L3 in variants:
        db = make_db(dL, L3)
        res = []
        for _, p in pts.iterrows():
            s_dat = p.x_Mo + p.x_Ta
            r = p.x_Mo / s_dat
            s_mod = bisect(lambda s: has_bcc(db, r * s, (1 - r) * s), 1e-4, 0.08)
            res.append(s_mod - s_dat)
            rows.append(dict(variant=name, dL=dL, L3=L3, x_Mo=p.x_Mo, x_Ta=p.x_Ta,
                             s_data=round(s_dat, 4), s_model=round(s_mod, 4)))
        xb = {Tk: binary_solvus(db, Tk) for Tk in (773, 873, 973, 1073)}
        summ.append(dict(variant=name, dL=dL, L3=L3,
                         **{f"xMo_alpha_{Tk}K_pct": round(100 * x, 3) for Tk, x in xb.items()},
                         beta_transus_2Mo_K=round(beta_transus(db, 0.02)),
                         beta_transus_5Mo_K=round(beta_transus(db, 0.05)),
                         hcp_solvus_rms=round(float(np.sqrt(np.mean(np.square(res)))), 4),
                         hcp_solvus_mean=round(float(np.mean(res)), 4)))
        print(summ[-1], flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(out, "ternary_solvus.csv"), index=False)
    pd.DataFrame(summ).to_csv(os.path.join(out, "variants.csv"), index=False)


if __name__ == "__main__":
    main(sys.argv[1])
