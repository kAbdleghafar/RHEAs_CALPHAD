"""
Annealed ternary alloys (annealed_ternary.csv: phases with Al and X content, at.%) against a database, ordered bcc allowed.   python check_annealed.py DB.tdb OUT.csv [PART PARTS]
"""
import os, sys, warnings
import numpy as np, pandas as pd
from pycalphad import Database
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test")); sys.path.insert(0, os.path.join(HERE, "..", "test2"))
from robust import robust_eq
from ordering import eigen

db = Database(sys.argv[1]); d = pd.read_csv(os.path.join(HERE, "annealed_ternary.csv")).fillna("")
if os.environ.get("SYSTEM"): d = d[d.Xel == os.environ["SYSTEM"]]                # e.g. SYSTEM=Cr
i, n = (int(a) for a in sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
out = []
for r in d.iloc[i::n].itertuples():
    el = {"Al": r.Al, r.Xel: r.X, "Ti": 100 - r.Al - r.X}
    res, _ = robust_eq(db, el, r.T_K, pdens=(60, 120, 300, 700))
    calc = {}
    for p, f, x, o in res:
        if f > .02: calc[p.replace("B2_BCC", "bcc")] = x
    meas = {q.split()[0]: (float(q.split()[1]), float(q.split()[2])) for q in r.phases.split("; ")}
    X = lambda q, e: q.get(e, q.get(e.upper(), 0.))
    b = calc.get("bcc")
    row = dict(system=f"Al-{r.Xel}-Ti", T_K=r.T_K, alloy=r.alloy, measured="+".join(sorted(meas)), calculated="+".join(sorted(calc)), right=int(set(meas) == set(calc)))
    if "bcc" in meas:
        al, x = meas["bcc"]
        c = {"Al": al / 100, r.Xel: x / 100, "Ti": 1 - (al + x) / 100}
        row.update(order_measured=r.order_after_quenching, order_calculated="B2" if eigen(db, c, float(r.T_K))[0] < 0 else "A2")
        if b and len(meas) > 1: row.update(dAl_bcc=round(X(b, "Al") - al, 1), dX_bcc=round(X(b, r.Xel) - x, 1))
    out.append(row)
pd.DataFrame(out).to_csv(sys.argv[2], index=False)
