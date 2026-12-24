"""Phases of the alloys in alloys.csv.   python run5.py DB.tdb OUT.csv [PART N_PARTS]"""
import os, sys
import pandas as pd
from pycalphad import Database
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "test"))
from robust import robust_eq  # noqa: E402
E = ["Al", "Cr", "Mo", "Nb", "Ta", "Ti", "V", "Zr"]
if __name__ == "__main__":
    db = Database(sys.argv[1]); i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 3 else (0, 1)
    d = pd.read_csv(os.path.join(H, "alloys.csv")); rows = []
    for _, r in d.iloc[i::n].iterrows():
        x = {e: float(r[e]) for e in E if r[e] > 0}; t = sum(x.values()); res, info = robust_eq(db, {e: 100 * q / t for e, q in x.items()}, float(r.T_K))
        for p, f, c, o in res: rows.append(dict(id=r.id, T_K=r.T_K, G=info["G"], phase=p, mole_percent=round(100 * f, 2), order=o, **{e: c.get(e) for e in E}))
        pd.DataFrame(rows).to_csv(sys.argv[2], index=False); print(r.id, r.T_K, [(p, round(100 * f, 1), o) for p, f, _, o in res], {k: v for k, v in info.items() if k != "mu"}, flush=True)
