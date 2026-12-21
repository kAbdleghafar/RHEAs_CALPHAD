"""Primary solidification phase (first solid on cooling) of the as-cast ternary alloys, measured against calculated.
Data: Sun et al. 2024 Table 2 (a1-a23; a7 and a13 have no primary phase) and Cui et al. 2016 Table 1 (#1-#26).

    python liquidus.py             (about 1 min)   -> liquidus.csv

Also the lowest temperature with liquid + C15 in Ti-V-Zr (eutectic, 1485 K by DTA)."""
import csv
import os
import warnings
from multiprocessing import Pool
from pycalphad import Database
import models as m
from score_tielines import phases
warnings.filterwarnings("ignore")
SUN = {"bcc": [(6.5, 59.4, 34.1), (9.8, 59.2, 31.0), (9.3, 54.6, 36.1), (18.4, 50.3, 31.3), (20.7, 49.5, 29.8), (20.3, 44.8, 34.9),
               (19.8, 32.5, 47.7), (13.6, 33.6, 52.8), (10.3, 36.8, 52.9), (6.0, 38.0, 56.0), (2.9, 39.5, 57.6)],
       "C15": [(4.8, 47.4, 47.8), (5.0, 49.2, 45.8), (7.4, 46.6, 46.0), (6.1, 50.6, 43.3), (7.8, 51.2, 41.0)],
       "C14": [(12.2, 49.6, 38.2), (14.8, 47.2, 38.0), (12.3, 44.9, 42.8), (14.7, 40.5, 44.8), (11.3, 43.0, 45.7)]}
CUI = {"bcc": [(11.85, 32.9, 55.25), (33, 35.04, 31.96), (22.98, 37.23, 39.79), (31.96, 40.02, 28.02), (10.93, 40.2, 48.87), (5.82, 39.19, 54.99),
               (24.65, 43.92, 31.43), (18.85, 43.17, 37.98), (6.16, 43.59, 50.25), (1.91, 43.17, 54.92), (20.13, 46.56, 33.31),
               (34.67, 47.74, 17.59), (19.8, 50.3, 29.9), (15.78, 52.38, 31.84), (18.85, 53.33, 27.82), (22.75, 53.21, 24.04), (11.81, 57.24, 30.95),
               (6.77, 56.29, 36.94), (4.84, 57.36, 37.8), (10.8, 59.26, 29.94), (11.7, 63.3, 25.0), (9.73, 65.32, 24.95), (40.85, 48.09, 11.06)],
       "C15": [(6.03, 46.73, 47.24), (3.08, 47.74, 49.18), (3.0, 49.82, 47.18)]}
S2, S3 = m.SUN_C15 + m.SUN_C14, m.SUN_SOL
LAV = m.VZR_CUI + S2 + m.TIVZR_FIT
CASES = {"RHEA9": [], "all of Sun + Ti-V-Zr": LAV + S3, "Laves only": LAV, "Laves + liquid of Sun": LAV + S3[:3]}
for w in (13, 20, 40, 60, 80):
    CASES[f"Laves only, L(liq,Ti,V,Zr)={w}"] = LAV + [("L(LIQUID,TI,V,ZR;0)", f"{w * 1000}")]
for w in (15, 30):
    CASES[f"Laves only, L(liq,Nb,V,Zr)={w}"] = LAV + [("L(LIQUID,NB,V,ZR;0)", f"{w * 1000}")]


def primary(db, els, x):
    lo, hi = 1400, 2600                          # liquid only at hi
    while hi - lo > 1:
        q = (lo + hi) / 2
        only = {p[0] for p in phases(db, els, x, q)[0]} == {"LIQUID"}
        lo, hi = (lo, q) if only else (q, hi)
    s = {p[0] for p in phases(db, els, x, lo - 1)[0]} - {"LIQUID"}
    return "/".join(sorted(p.split("_")[0].lower().replace("c1", "C1") for p in s))


def run(n):
    db = Database.from_string(m.apply(CASES[n]), fmt="tdb")
    r = [n]
    for sysn, D in (("NB-V-ZR", SUN), ("TI-V-ZR", CUI)):
        if (sysn == "TI-V-ZR" and "liq,Nb" in n) or (sysn == "NB-V-ZR" and "liq,Ti" in n):
            r.append("")
            continue
        r.append("; ".join(f"{k} {sum(primary(db, sysn.split('-'), x) == k for x in v)}/{len(v)}" for k, v in D.items()))
    lo, hi = 1400, 1560
    while hi - lo > 1:
        q = (lo + hi) / 2
        liq = any({"LIQUID", "C15_LAVES"} <= {p[0] for p in phases(db, ["TI", "V", "ZR"], x, q)[0]}
                  for x in [(5, 60, 35), (8, 50, 42), (10, 45, 45), (14, 40, 46), (3, 50, 47)])
        lo, hi = (lo, q) if liq else (q, hi)
    return r + [round(hi)]


if __name__ == "__main__":
    with Pool(4) as p, open(os.path.join(m.HERE, "liquidus.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["model", "Nb-V-Zr primary phase right", "Ti-V-Zr primary phase right", "Ti-V-Zr eutectic K (1485)"])
        for r in p.imap(run, CASES, chunksize=1):
            w.writerow(r)
            print(*r, sep=" | ", flush=True)
