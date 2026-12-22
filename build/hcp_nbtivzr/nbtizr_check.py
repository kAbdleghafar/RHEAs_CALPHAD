"""Nb-Ti-Zr with the forced hcp term of -120 kJ/mol (forced_hcp.py) against RHEA9.    python nbtizr_check.py  (under 1 min)
-> nbtizr_check.txt (redirect)

At 973 K hcp exists on the Ti-Zr edge only near pure Ti and pure Zr. The maps show where it appears inside the ternary."""
import os
import sys
import warnings
from multiprocessing import Pool
from pycalphad import Database
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "vzr_ternary"))
import models as m  # noqa: E402
from score_tielines import phases  # noqa: E402
warnings.filterwarnings("ignore")
E3 = ["NB", "TI", "ZR"]
TERM = "L(HCP_A3,NB,TI,ZR:VA;0)"
NB = (1, 5, 10, 15, 20, 30, 40)
TI = range(5, 100, 10)                       # Ti/(Ti+Zr) in %
ALLOYS = [("Ti-13Nb-13Zr (wt.%)", (7.7, 84.5, 7.8)), ("NbTiZr", (1, 1, 1)), ("Nb10Ti45Zr45", (10, 45, 45)), ("Nb20Ti40Zr40", (20, 40, 40))]


def run(a):
    val, T = a
    db = Database.from_string(m.apply(m.MODELS["adopted"] + ([(TERM, f"{val * 1000}")] if val else [])), fmt="tdb")
    has = lambda x, t: any(p[0] == "HCP_A3" for p in phases(db, E3, x, t)[0])
    out = [f"L(hcp,Nb,Ti,Zr) = {val} kJ/mol, {T} K   (# = hcp present, . = none; columns Ti/(Ti+Zr) = {', '.join(map(str, TI))} %)"]
    for n in NB:
        out.append(f"   Nb {n:2d}%  " + " ".join("#" if has((n, (100 - n) * t / 100, (100 - n) * (100 - t) / 100), T) else "." for t in TI))
    if T == 973:
        for name, x in ALLOYS:
            lo, hi = 600, 1300
            while hi - lo > 4:
                q = (lo + hi) / 2
                lo, hi = (q, hi) if has(x, q) else (lo, q)
            out.append(f"   {name}: hcp below {round(hi)} K" if lo > 600 else f"   {name}: no hcp above 600 K")
    return "\n".join(out)


if __name__ == "__main__":
    with Pool(4) as p:
        for s in p.map(run, [(0, 973), (-120, 973), (0, 1073), (-120, 1073)], chunksize=1):
            print(s)
