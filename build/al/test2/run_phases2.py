"""
E1: phases of the alloys in phases_measured.csv.   python run_phases2.py DB.tdb OUT.csv [PART N_PARTS]
"""
import json
import os
import sys

import pandas as pd
from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test"))
from robust import robust_eq  # noqa: E402

E = ["Ta", "Nb", "Mo", "Cr", "Ti", "Al"]
if __name__ == "__main__":
    db = Database(sys.argv[1])
    i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 3 else (0, 1)
    d = pd.read_csv(os.path.join(HERE, "phases_measured.csv"))
    out = []
    for k, r in d.iloc[i::n].iterrows():
        ph, info = robust_eq(db, {e: r[e] for e in E if r[e] > 0}, r.T_K)
        out.append(dict(row=k, alloy=r.alloy, T_K=r.T_K, phases=json.dumps(ph), G=info["G"], runs=info.get("runs"), at_minimum=info.get("at_minimum")))
        pd.DataFrame(out).to_csv(sys.argv[2], index=False)
        print(r.alloy, r.T_K, [(p, round(100 * f, 1), o) for p, f, _, o in ph], info, flush=True)
