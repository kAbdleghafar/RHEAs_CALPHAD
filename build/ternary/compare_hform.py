"""BCC enthalpy of formation (relative to SER, 300 K) from a TDB vs. DFT points.
Usage: python compare_hform.py db.tdb points.csv [label]"""
import sys, warnings
import numpy as np, pandas as pd
from pycalphad import Database, calculate
warnings.filterwarnings("ignore")
EL = ["Ti", "Mo", "Nb", "Ta", "Zr", "Hf", "Cr", "V", "W"]

def h_bcc(db, x, T=300.0):
    els = sorted(e.upper() for e, v in x.items() if v > 0)
    comps = els + ["VA"]
    pt = [x[e.capitalize()] for e in els] + [1.0]
    r = calculate(db, comps, "BCC_A2", T=T, P=101325, N=1, points=np.array([pt]), output="HM")
    return float(np.squeeze(r.HM.values)) / 1000.0

def main(tdb, pts, label="calc"):
    db = Database(tdb)
    d = pd.read_csv(pts)
    out = []
    for _, r in d.iterrows():
        x = {e: float(r[e]) for e in EL if e in r and float(r[e]) > 0}
        s = sum(x.values()); x = {k: v / s for k, v in x.items()}
        out.append(h_bcc(db, x))
    d[label] = np.round(out, 2)
    d["diff"] = np.round(d[label] - d["HForm_kJ_per_mol_atom"], 2)
    return d

if __name__ == "__main__":
    d = main(*sys.argv[1:])
    print(d[["composition", "calc", "HForm_kJ_per_mol_atom", d.columns[-2], "diff"]].to_string(index=False))
