"""python hf_binaries.py -> hf_binaries.txt : RHEA9 (Zr impurity included) against the phases seen by Krug et al. 1975 and Carpenter et al. 1971,
for shifts of the bcc L0 of Hf-Ta and Hf-Nb. A = hcp, B1/B2 = Hf-rich / Ta-rich bcc (divided at 60 at.% Ta)."""
import csv
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from multiprocessing import Pool
import numpy as np
from pycalphad import Database, equilibrium, variables as v
from bcc import HERE, TDB, Bcc
RAW = open(TDB).read()
PAR = {"TA": ("PARAMETER L(BCC_A2,HF,TA:VA;0) 0.01 ", 22945.8), "NB": ("PARAMETER L(BCC_A2,HF,NB:VA;0) 0.01 ", 22713.5)}
PTS = list(csv.DictReader(open(os.path.join(HERE, "hf_binaries_points.csv"))))
E = ["HF", "NB", "TA", "TI", "ZR"]


def state(db, el, x5, zr, T):
    q = equilibrium(db, ["HF", el, "ZR", "VA"], ["BCC_A2", "HCP_A3"], {v.X(el): x5 / 100, v.X("ZR"): zr / 100, v.T: T + 273.15, v.P: 101325, v.N: 1}, calc_opts={"pdens": 1000})
    ph, f, x = q.Phase.values.ravel(), q.NP.values.ravel(), q.X.sel(component=el).values.ravel()
    k = [(p, float(y)) for p, n, y in zip(ph, f, x) if p and n > 1e-4]
    b = sorted(y for p, y in k if p == "BCC_A2")
    a = any(p == "HCP_A3" for p, _ in k)
    if len(b) > 1 and b[-1] - b[0] > .02:
        s = "A+B1+B2" if a else "B1+B2"
    elif a:
        s = "A+B" if el == "NB" else ("A+B1" if b and b[0] < .6 else "A+B2")
    else:
        s = "B"
    return s, [round(100 * y) for y in b]


def run(job):
    el, d = job
    s, L = PAR[el]
    assert s + str(L) + ";" in RAW
    db = Database(RAW.replace(s + str(L) + ";", f"{s}{L + d * 1000};"))
    r = [state(db, el, float(p["x5_at"]), float(p["zr_at"]), float(p["T_C"])) for p in PTS if p["system"][3:].upper() == el]
    b = Bcc(["HF", el], {(("HF", el), 0): (1000 * d, 0)})
    top = max((b.solvus([1 - z, z]), z) for z in np.arange(.3, .85, .05))
    tie = b.second([.4, .6], 1373) if el == "TA" else None
    return el, d, r, top, Bcc(E, {(("HF", el), 0): (1000 * d, 0)}).solvus([1] * 5)


if __name__ == "__main__":
    out = open(os.path.join(HERE, "hf_binaries.txt"), "w")

    def p(*a):
        print(*a, flush=True); print(*a, file=out, flush=True)
    jobs = [("TA", d) for d in (0, -.5, -1, -1.5, -2, -3, .5, 1)] + [("NB", d) for d in (0, -2, -4, 2)]
    with Pool(4) as pool:
        for el, d, r, top, q in pool.imap(run, jobs):
            pts = [x for x in PTS if x["system"][3:].upper() == el]
            ok = [s == o["observed"] for (s, _), o in zip(r, pts)]
            p(f"Hf-{el.title()} L0 {d:+.1f} kJ/mol: {sum(ok)}/{len(ok)} phase sets right; bcc gap top {top[0]:.0f} K at {100 * top[1]:.0f} at.% {el.title()}; HfNbTaTiZr solvus {q:.0f} K")
            p("    wrong:", "; ".join(f"{o['x5_at']} {el.title()} {o['T_C']}C saw {o['observed']} calc {s}{b}" for (s, b), o, k in zip(r, pts, ok) if not k) or "none")
