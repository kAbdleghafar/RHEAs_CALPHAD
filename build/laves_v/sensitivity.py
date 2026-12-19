"""
Sensitivity of the V-Laves alloys to the estimated C15 endmembers V:NB and V:TI
(V on the small-atom site, Nb/Ti on the large-atom site; RHEA9 estimate +60000 J/mol-formula
relative to 2 GHSER_V + GHSER_X).

    python sensitivity.py OUT_CSV

For each value E (both endmembers set to E + 2 GHSERVV + GHSER_X):
  - binary V-Nb and V-Ti at 1073-1773 K: is C15 stable anywhere (it must not be; neither
    binary has a Laves phase);
  - NbTiVZr and NbTiV2Zr at 1473 K, HfNbTiVZr at 1073 and 873 K: C15 phase fraction and
    its large-site occupancy.
"""
import os
import re
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
PH = ["BCC_A2", "C15_LAVES", "HCP_A3", "LIQUID"]
ALLOYS = [("NbTiVZr", {"NB": .25, "TI": .25, "V": .25, "ZR": .25}, 1473),
          ("NbTiV2Zr", {"NB": .2, "TI": .2, "V": .4, "ZR": .2}, 1473),
          ("HfNbTiVZr", {"HF": .2, "NB": .2, "TI": .2, "V": .2, "ZR": .2}, 1073),
          ("HfNbTiVZr", {"HF": .2, "NB": .2, "TI": .2, "V": .2, "ZR": .2}, 873)]


def make_db(E):
    txt = open(TDB).read()
    for X, ser in (("NB", "GHSERNB"), ("TI", "GHSERTI")):
        txt = re.sub(rf"PARAMETER G\(C15_LAVES,V:{X};0\).*?!\n",
                     f"PARAMETER G(C15_LAVES,V:{X};0) 298.15 {E:+.1f}+{ser}+2*GHSERVV; 6000 N !\n", txt)
    return Database(txt)


def eq(db, x, T):
    els = sorted(x)
    conds = {v.T: T, v.P: 101325, v.N: 1}
    for e in els[:-1]:
        conds[v.X(e)] = x[e]
    r = equilibrium(db, els + ["VA"], PH, conds, calc_opts={"pdens": 1000})
    out = {}
    ph, f = r.Phase.values.squeeze(), r.NP.values.squeeze()
    Y = r.Y.values.squeeze()
    for i, p in enumerate(ph):
        if p and f[i] > 1e-4:
            out[p] = out.get(p, 0) + float(f[i])
            if p == "C15_LAVES":
                cons = [str(s) for s in sorted(db.phases["C15_LAVES"].constituents[1])]
                # the large-atom site is the second sublattice
                consA = sorted(db.phases["C15_LAVES"].constituents[0])
                nA = len([c for c in consA if c.name in els])
                yB = Y[i][nA:nA * 2]
                out["C15_site2"] = "/".join(f"{e}{y:.2f}" for e, y in zip(els, yB) if y > 0.02)
    return out


def main(out):
    rows = []
    for E in (60000, 30000, 15000, 0, -15000, -30000):
        db = make_db(E)
        bin_c15 = []
        for X in ("NB", "TI"):
            for T in (1073, 1273, 1473, 1773):
                for xv in np.arange(0.1, 0.95, 0.05):
                    o = eq(db, {"V": round(xv, 3), X: round(1 - xv, 3)}, T)
                    if "C15_LAVES" in o:
                        bin_c15.append(f"V-{X} {T}K xV={xv:.2f}")
                        break
        rec = dict(E=E, binary_C15=";".join(bin_c15) or "none")
        for name, x, T in ALLOYS:
            o = eq(db, x, T)
            rec[f"{name}_{T}K"] = "+".join(sorted(k for k in o if k != "C15_site2"))
            rec[f"{name}_{T}K_laves_frac"] = round(o.get("C15_LAVES", 0.0), 3)
            rec[f"{name}_{T}K_site2"] = o.get("C15_site2", "")
        print(rec, flush=True)
        rows.append(rec)
    pd.DataFrame(rows).to_csv(out, index=False)


if __name__ == "__main__":
    main(sys.argv[1])
