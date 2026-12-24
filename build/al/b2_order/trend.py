"""Ordering temperature of bcc against the Al content, Ti:Nb = 1:1 and pure Ti (metastable), database of argv[1]."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "test2"))
from ordering import tord
from pycalphad import Database
db = Database(sys.argv[1])
for n, m in (("Ti", {"Ti": 1.}), ("Nb", {"Nb": 1.}), ("Ti:Nb 1:1", {"Ti": .5, "Nb": .5}), ("Ti:Mo 1:1", {"Ti": .5, "Mo": .5}), ("Ti:Ta 1:1", {"Ti": .5, "Ta": .5})):
    print(n, [(a, round(tord(db, {"Al": a / 100, **{k: v * (1 - a / 100) for k, v in m.items()}}) or 0)) for a in (10, 15, 20, 23.5, 25, 30, 35)], flush=True)
