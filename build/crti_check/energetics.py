"""
Energetics of the Cr-Ti assessments (kJ/mol of atoms), to compare with the PBE formation
energy of C15 Cr2Ti (../laves_v/dft/results.csv, -10.96 kJ/mol-atom vs bcc Cr + hcp Ti):
  Laves Cr2Ti (Cr:Ti endmember) formation enthalpy at 298 K and Gibbs energy at 1273 K, relative
  to bcc Cr + hcp Ti; bcc enthalpy of mixing (298 K) and excess Gibbs energy (1273 K) at x = 0.5.

    python energetics.py OUT_CSV NAME=TDB [...]
"""
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate

C = ["CR", "TI", "VA"]


def g(db, ph, pts, T, out):
    return float(getattr(calculate(db, C, ph, T=T, P=101325, N=1, points=np.array([pts]), output=out), out).values.squeeze())


def main(out, specs):
    rows = []
    for spec in specs:
        name, path = spec.split("=", 1)
        db = Database(path)
        r = {"tdb": name}
        for T, o, lab in ((298.15, "HM", "dH298"), (1273, "GM", "dG1273")):
            ref = 2 / 3 * g(db, "BCC_A2", [1, 0, 1], T, o) + 1 / 3 * g(db, "HCP_A3", [0, 1, 1], T, o)
            for ph in ("C14_LAVES", "C15_LAVES", "C36_LAVES"):
                if ph in db.phases:
                    # 2SL: (Cr)2(Ti)1 site fractions [Cr, Ti | Cr, Ti]; 3SL (00Zhu): (Cr)(Cr,Ti)(Cr,Ti)
                    n = len(db.phases[ph].sublattices)
                    pts = [1, 0, 0, 1] if n == 2 else [1, 1, 0, 0, 1]
                    r[f"{ph[:3]}_{lab}"] = round((g(db, ph, pts, T, o) - ref) / 1e3, 2)
            e = 1e-12
            gb = [g(db, "BCC_A2", [1 - x, x, 1], T, o) for x in (e, 0.5, 1 - e)]
            ideal = 0 if o == "HM" else 8.314462618 * T * np.log(0.5)
            r[f"bcc_{'Hmix' if o == 'HM' else 'Gex'}_{int(T)}"] = round((gb[1] - 0.5 * gb[0] - 0.5 * gb[2] - ideal) / 1e3, 2)
        rows.append(r)
        print(r, flush=True)
    pd.DataFrame(rows).to_csv(out, index=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
