"""Fit the Ti-V-Zr terms on the RHEA9 binaries with the V-Zr of Cui 2016, to the measured tie-lines (tielines.csv, use = 1).

Forms tried (J/mol):
  A  L(BCC,TI,V,ZR;0) constant            1 parameter
  B  A + slope in T                       2
  C  three composition-dependent bcc terms (v_Ti, v_V, v_Zr), constants    3
each with or without two C15 terms for the Ti solubility: L(C15,TI,V:ZR;0) and G(C15,TI:ZR).
Cost: rms composition error (at.%), a missing phase counting as 25 at.% per component.

    python fit_tivzr.py            (about 1 min)   -> fit_tivzr.csv"""
import csv
import os
import sys
import warnings
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize
from pycalphad import Database
import models as m
from score_tielines import load, phases, match
warnings.filterwarnings("ignore")
DATA = {k: d for k, d in load().items() if k[0] == "Ti-V-Zr"}
BASE = m.apply(m.VZR_CUI + m.SUN_SOL + m.SUN_C15 + m.SUN_C14)
# keep only what Ti-V-Zr needs, so that each trial loads fast
import re
OTHER = {"CR", "HF", "MO", "NB", "TA", "W"}
SMALL = re.sub(r"PARAMETER [GL]\((\w+),([^;]*);\d\)[^!]*!",
               lambda k: "" if OTHER & set(re.split(r"[,:]", k.group(2))) else k.group(0), BASE)


def params(form, p):
    p = [1e3 * z for z in p]
    n = {"A": 1, "B": 2, "C": 3}[form[0]]
    if form[0] == "C":
        out = [(f"L(BCC_A2,TI,V,ZR:VA;{i})", f"{z:.1f}") for i, z in enumerate(p[:3])]
    else:
        out = [("L(BCC_A2,TI,V,ZR:VA;0)", f"{p[0]:.1f}" + (f"+{p[1] / 1e3:.4f}*T" if n == 2 else ""))]
    if form.endswith("+C15"):
        out += [("L(C15_LAVES,TI,V:ZR;0)", f"{p[n]:.1f}"), m.g("C15_LAVES", "TI", "ZR", f"{p[n + 1]:.1f}")]
    return out


def cost(p, form, full=False):
    db = Database.from_string(m.apply(params(form, p), SMALL), fmt="tdb")
    s = n = ok = 0
    for (_, al, T), d in DATA.items():
        c = phases(db, ["TI", "V", "ZR"], d["x"], T, ["BCC_A2", "HCP_A3", "C15_LAVES"])[0]
        e = match(d["ph"], c)
        k = sum(b for _, b in e)
        s += sum(a for a, _ in e) + 25 ** 2 * (3 * len(d["ph"]) - k)
        n += 3 * len(d["ph"])
        ok += sorted(q for q, _ in d["ph"]) == sorted(q[0] for q in c)
    r = np.sqrt(s / n)
    return (r, ok) if full else r


STARTS = {"A": [[20], [60]], "B": [[20, 20], [80, -20]], "C": [[20, 20, 20], [60, 60, 0], [0, 60, 60]]}


def run(a):
    form, s = a
    x0 = np.array(s + ([-20, 40] if form.endswith("+C15") else []), float)
    sim = np.vstack([x0] + [x0 + np.eye(len(x0))[i] * 25 for i in range(len(x0))])
    r = minimize(cost, x0, args=(form,), method="Nelder-Mead", options=dict(maxfev=70 if len(x0) < 4 else 130, initial_simplex=sim, xatol=.3, fatol=.01))
    c, ok = cost(r.x, form, True)
    return form, s, r.x.round(1).tolist(), round(c, 2), ok


if __name__ == "__main__":
    print("no ternary:", cost([0], "A", True), "of", len(DATA))
    jobs = [(f, s) for f in ("A", "A+C15", "B+C15", "C", "C+C15") for s in STARTS[f[0]]]
    with Pool(4) as p, open(os.path.join(m.HERE, "fit_tivzr.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("form start parameters_kJ_or_J/K cost_at% phase_sets_right_of_14".split())
        for r in p.imap(run, jobs, chunksize=1):
            print(*r, flush=True)
            w.writerow(r)
