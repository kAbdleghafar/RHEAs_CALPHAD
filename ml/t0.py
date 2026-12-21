"""
T0(bcc/hcp): the highest temperature below the solidus at which hcp has a lower Gibbs energy than
bcc at the same composition (no partitioning). Below T0 a diffusionless bcc -> hcp (martensitic)
transformation is thermodynamically possible; above it, it is not. Both phases are single-sublattice
substitutional solutions with interstitial VA, so G is evaluated at the alloy composition directly.

    python t0.py      (after the tier-B and tier-C screens; before features.py) -> data/t0.csv (key, T0_bcc_hcp_K; 300 K if hcp is never lower above 300 K)
"""
import os

import numpy as np
import pandas as pd
from pycalphad import Database, calculate

ELEMENTS = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "database", "RHEA9-SGTE.tdb")
T = np.arange(300.0, 2501.0, 5.0)


def gibbs(db, x, phase):
    els = [e for e in ELEMENTS if x[e] > 0]
    comps = [e.upper() for e in els] + ["VA"]
    # site fractions in pycalphad order: sublattice 1 constituents sorted, then VA
    pts = np.array([[x[e] for e in sorted(els, key=str.upper)] + [1.0]])
    r = calculate(db, comps, phase, T=T, P=101325, N=1, points=pts, output="GM")
    return r.GM.values.squeeze()


def main():
    db = Database(TDB)
    a = pd.read_csv(os.path.join(HERE, "data", "tierA.csv"))
    bl = pd.read_csv(os.path.join(HERE, "data", "tierB_labels.csv"))
    bc = pd.read_csv(os.path.join(HERE, "data", "tierB_calphad.csv"))
    bc["key"] = bl.key.values
    cc = pd.read_csv(os.path.join(HERE, "data", "tierC_calphad.csv"))
    cc["key"] = cc.composition
    d = pd.concat([a, bc, cc], ignore_index=True)
    out = []
    for _, r in d.iterrows():
        x = {e: float(r[e]) for e in ELEMENTS}
        s = sum(x.values()); x = {e: v / s for e, v in x.items()}
        dg = gibbs(db, x, "HCP_A3") - gibbs(db, x, "BCC_A2")
        below = T[(dg < 0) & (T < r.T_solidus_K)]
        out.append(dict(key=r.key, T0_bcc_hcp_K=float(below.max()) if len(below) else 300.0,
                        dG_hcp_bcc_300K=float(dg[0])))
    o = pd.DataFrame(out)
    o.to_csv(os.path.join(HERE, "data", "t0.csv"), index=False)
    print(o.describe().round(1).to_string())


if __name__ == "__main__":
    main()
