"""Trial databases against data that were not fitted.      python validate.py   (about 1 min)   -> validate.csv"""
import csv
import os
import re
import sys
import warnings
from multiprocessing import Pool
from pycalphad import Database
import models as m
from score_tielines import phases, score
warnings.filterwarnings("ignore")
# Nowikow and Baer 1958, 1023 K, read off Fig. 8 of Cui et al. (at.% Ti, V, Zr; about +-1): number of phases
NOWIKOW = [((51, 48.5, .5), 1), ((64, 30, 6), 1), ((62, 25.5, 12.5), 1), ((76, 16.5, 7.5), 1), ((62, 12, 26), 1), ((53, 12.5, 34.5), 1),
           ((37, 13.5, 49.5), 1), ((86.5, 5, 8.5), 1), ((44, 7, 49), 1), ((23.5, 54, 22.5), 2), ((36.5, 42.5, 21), 2), ((31, 37.5, 31.5), 2),
           ((39.5, 26, 34.5), 2), ((19, 8, 73), 2)]
ALLOYS = [("NbVZr", 1373, "28% bcc + 72% C14/C15"), ("NbTiVZr", 1473, "BCC (King, Yurchenko)"), ("Nb2Ti2V2Zr1", 1473, "BCC (King)"),
          ("NbTiVZr2", 1473, "BCC (King)"), ("NbTiV2Zr", 1473, "2 BCC + 2nd phase (Senkov)"), ("NbTiVZr", 1273, "Nb-V bcc + Zr-rich (Yurchenko)"),
          ("NbTiVZr", 1073, "Nb-V bcc + Zr-rich (Yurchenko)"), ("Nb2Ti2V2Zr1", 973, "BCC + HCP (King)"), ("NbTiVZr", 973, "BCC + HCP + C15 (King)"),
          ("NbTiVZr2", 973, "2 BCC + HCP + C15 (King)"), ("HfNbTiVZr", 1173, "BCC + Laves (Fazakas)"), ("CrNbTiVZr", 1473, "BCC + Laves (Senkov)"),
          ("HfNbTiZr", 1473, "BCC"), ("NbTaTiVZr", 1473, "2 BCC (compiled)")]


def parse(s):
    return {a.upper(): float(b or 1) for a, b in re.findall(r"([A-Z][a-z]?)([0-9.]*)", s)}


def run(name):
    text = m.apply(m.MODELS[name])
    db = Database.from_string(text, fmt="tdb")
    r = {"model": name, "tie-lines": re.sub(r"^.{28} ", "", score(name, text=text)[0])}
    tvz = ["TI", "V", "ZR"]
    st = lambda x, T: [p[0] for p in phases(db, tvz, x, T)[0]]
    lo, hi = 1380, 1580
    while hi - lo > 2:
        q = (lo + hi) / 2
        liq = any({"LIQUID", "C15_LAVES"} <= set(st(x, q)) for x in [(5, 60, 35), (8, 50, 42), (10, 45, 45), (14, 40, 46), (3, 50, 47)])
        lo, hi = (lo, q) if liq else (q, hi)
    r["liquid + C15 down to (1485 K)"] = round(hi)
    three = [T for T in range(700, 1000, 20) if any(sorted(st((i, j, 100 - i - j), T)) == ["BCC_A2", "BCC_A2", "C15_LAVES"]
                                                    for i in (10, 20, 30, 40) for j in (30, 45, 60) if i + j < 95)]
    r["bcc+bcc+C15 down to (803 K)"] = min(three) if three else ">1000"
    r["1023 K section, number of phases right (of 14)"] = sum((len(st(x, 1023)) == 1) == (n == 1) for x, n in NOWIKOW)
    for a, T, obs in ALLOYS:
        c = parse(a)
        p = phases(db, list(c), list(c.values()), T)[0]
        r[f"{a} {T} K [{obs}]"] = " + ".join(f"{100 * n:.0f}% {q.split('_')[0]} " + "/".join(f"{z:.0f}" for z in x) for q, x, n in p)
    return r


if __name__ == "__main__":
    names = sys.argv[1:] or [k for k in m.MODELS if "published" not in k]
    with Pool(4) as p:
        rows = p.map(run, names, chunksize=1)
    with open(os.path.join(m.HERE, "validate.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["check"] + names)
        for k in list(rows[0])[1:]:
            w.writerow([k] + [r[k] for r in rows])
            print(k)
            for n, r in zip(names, rows):
                print(f"      {n:26s} {r[k]}")
