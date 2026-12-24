"""
Phases of the alloys in alloys.csv.   python run3.py DB.tdb OUT.csv [PART N_PARTS]
"""
import os
import sys

import pandas as pd
from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test"))
from robust import robust_eq  # noqa: E402

E = ["Al", "Mo", "Nb", "Ta", "Ti", "Zr"]
if __name__ == "__main__":
    db = Database(sys.argv[1])
    i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 3 else (0, 1)
    d = pd.read_csv(os.path.join(HERE, "alloys.csv"))
    d = d[d.alloy.str.startswith(os.environ.get("ALLOY", ""))]
    rows = []
    for _, r in d.iloc[i::n].iterrows():
        res, info = robust_eq(db, {e: float(r[e]) for e in E if r[e] > 0}, r.T_K)
        for p, f, c, o in res:
            rows.append(dict(alloy=r.alloy, T_K=r.T_K, G=info["G"], phase=p, mole_percent=round(100 * f, 2), order=o, **{e: c.get(e) for e in E}))
        pd.DataFrame(rows).to_csv(sys.argv[2], index=False)
        print(r.alloy, r.T_K, [(p, round(100 * f, 1), o) for p, f, _, o in res], {k: v for k, v in info.items() if k != "mu"}, flush=True)
