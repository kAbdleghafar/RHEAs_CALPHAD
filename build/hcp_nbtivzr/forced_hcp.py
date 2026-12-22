"""What happens if an hcp ternary term is used to force the hcp phase reported at 973 K (King et al. 2019)?
    python forced_hcp.py     (about 1 min, 4 processes)   -> forced_hcp.csv

For each choice of term: the weakest value (20 kJ/mol steps) that puts hcp into NbTiVZr at 973 K, then the same database on alloys
observed without hcp and on the measured Ti-V-Zr tie-lines (Cui et al. 2016)."""
import csv
import os
import sys
import warnings
from multiprocessing import Pool
from pycalphad import Database
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "vzr_ternary"))
import models as m  # noqa: E402
from score_tielines import phases, score  # noqa: E402
warnings.filterwarnings("ignore")
E4 = ["NB", "TI", "V", "ZR"]
NBTIZR, TIVZR = "L(HCP_A3,NB,TI,ZR:VA;0)", "L(HCP_A3,TI,V,ZR:VA;0)"
CASES = {"none (RHEA9)": (), "Nb-Ti-Zr": (NBTIZR,), "Ti-V-Zr": (TIVZR,), "both, equal": (NBTIZR, TIVZR)}
KING = [("NbTiVZr0.5", (2, 2, 2, 1)), ("NbTiVZr", (1, 1, 1, 1)), ("NbTiVZr2", (1, 1, 1, 2))]
# observed without hcp at this temperature
NOHCP = [("NbTiVZr 1473 K (bcc)", E4, (1, 1, 1, 1), 1473), ("NbTiVZr2 1473 K (bcc)", E4, (1, 1, 1, 2), 1473),
         ("NbTiVZr0.5 1473 K (bcc)", E4, (2, 2, 2, 1), 1473),
         ("HfNbTiZr 1073 K (bcc)", ["HF", "NB", "TI", "ZR"], (1, 1, 1, 1), 1073),
         ("Hf28Nb5Ta5Ti35Zr28 1270 K (bcc)", ["HF", "NB", "TA", "TI", "ZR"], (28, 5, 5, 35, 28), 1270)]


def show(P):
    return " + ".join(f"{100 * n:.0f}% {q.split('_')[0]}" for q, x, n in sorted(P, key=lambda a: -a[2]))


def run(name):
    terms, base = CASES[name], m.MODELS["adopted"]
    value = 0
    db = Database.from_string(m.apply(base), fmt="tdb")
    while terms and value > -1200:
        value -= 20
        db = Database.from_string(m.apply(base + [(t, f"{value * 1000}") for t in terms]), fmt="tdb")
        if any(p[0] == "HCP_A3" for p in phases(db, E4, (1, 1, 1, 1), 973)[0]):
            break
    text = m.apply(base + [(t, f"{value * 1000}") for t in terms])
    r = {"hcp term": name, "value kJ/mol": value}
    for n, x in KING:
        r[f"{n} 973 K"] = show(phases(db, E4, x, 973)[0])
    for n, els, x, T in NOHCP:
        r[n] = show(phases(db, els, x, T)[0])
    r["tie-lines"] = score(name, text=text)[0].split("Nb-V-Zr", 1)[1]
    # Ti-V-Zr section at 1073 K: share of a 10 at.% grid with hcp (Cui: only next to the Zr corner)
    g = [(i, j, 100 - i - j) for i in range(10, 90, 10) for j in range(10, 90, 10) if i + j < 100]
    r["Ti-V-Zr 1073 K, grid points with hcp"] = f"{sum(any(p[0] == 'HCP_A3' for p in phases(db, ['TI', 'V', 'ZR'], x, 1073)[0]) for x in g)}/{len(g)}"
    return r


if __name__ == "__main__":
    with Pool(4) as p:
        R = p.map(run, CASES, chunksize=1)
    with open(os.path.join(HERE, "forced_hcp.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        for k in R[0]:
            w.writerow([k] + [r[k] for r in R])
            print(k, *[r[k] for r in R], sep=" | ")
