"""
Measured ordering temperatures of ternary alloys against a database.   python compare.py DB.tdb [OUT.csv]
T_calc = temperature at which disordered bcc at the composition of the alloy becomes unstable against B2 order (../test2/ordering.py).
"""
import os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test2"))
from ordering import tord
from pycalphad import Database
db = Database(sys.argv[1])
d = pd.read_csv(os.path.join(HERE, "ordering_ternary.csv"))
t = []
for _, r in d.iterrows():
    x = {k: v for k, v in {"Al": r.Al, r.Xel: r.X, "Ti": r.Ti}.items() if v > 0}
    s = sum(x.values()); t.append(tord(db, {k: v / s for k, v in x.items()}))
d["T_calc"] = [round(v) if v else np.nan for v in t]
d["diff"] = [0 if (r.T_low <= r.T_calc <= r.T_high or (r.kind in ("lower bound", "disputed") and r.T_calc >= r.T_low))      # difference to the nearest limit
             else r.T_calc - (r.T_low if (r.T_calc < r.T_low or r.kind in ("lower bound", "disputed")) else r.T_high) for r in d.itertuples()]
d["range"] = np.where((d.Xel == "Nb") & (d.X > 40), "Nb-rich, 11-18 Al", np.where(d.Al < 21, "17-20 Al", np.where(d.Al < 26, "22-26 Al", "30-40 Al")))
e = d[d.kind.isin(["exact", "range"])]
print(d[["system", "alloy", "Al", "X", "Ti", "source", "kind", "T_low", "T_high", "T_calc", "diff"]].to_string(index=False))
print(e.groupby(["system", "range"])["diff"].agg(n="count", mean="mean", mean_abs=lambda v: v.abs().mean()).round(0).to_string())
if len(sys.argv) > 2: d.to_csv(sys.argv[2], index=False)
