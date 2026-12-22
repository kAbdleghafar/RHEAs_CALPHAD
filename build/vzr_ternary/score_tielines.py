"""Score databases against the measured tie-lines of tielines.csv (rows with use = 1).

    python score_tielines.py [model ...]        models: keys of models.MODELS (default: all)

For each alloy: phases predicted at the measured overall composition against the measured phases, and the rms
composition difference (at.%) of the phases that are in both."""
import csv
import itertools
import os
import sys
import warnings
from multiprocessing import Pool
import numpy as np
from pycalphad import Database, equilibrium, variables as v
import models
warnings.filterwarnings("ignore")

NAME = {"bcc": "BCC_A2", "hcp": "HCP_A3", "C14": "C14_LAVES", "C15": "C15_LAVES"}
PH = ["BCC_A2", "HCP_A3", "C14_LAVES", "C15_LAVES", "LIQUID"]


def load():
    out = {}
    for r in csv.DictReader(l for l in open(os.path.join(models.HERE, "tielines.csv")) if l[0] != "#"):
        if r["use"] == "1":
            d = out.setdefault((r["system"], r["alloy"], int(r["T_K"])), dict(x=[float(r[f"a{i}"]) for i in (1, 2, 3)], ph=[]))
            d["ph"].append((NAME[r["phase"]], np.array([float(r[f"x{i}"]) for i in (1, 2, 3)])))
    return out


def phases(db, els, x, T, use=PH):
    """phases of one pycalphad equilibrium. Can miss a second bcc that gains only tens of J/mol (seen in Cr-Ta-Ti-V-W);
    calphad_screen.py uses seeded repeats and does not."""
    x = np.array(x, float) / sum(x)
    e = equilibrium(db, els + ["VA"], use, {v.T: T, v.P: 101325, v.N: 1, **{v.X(a): b for a, b in zip(els[1:], x[1:])}})
    p = [(str(q), 100 * X, float(n)) for q, n, X in zip(e.Phase.values.squeeze(), e.NP.values.squeeze(), e.X.values.squeeze()) if q and n > 1e-5]
    return [a for i, a in enumerate(p) if not any(a[0] == b[0] and abs(a[1] - b[1]).max() < 2 for b in p[:i])], e.MU.values.squeeze()


def match(meas, calc):
    """best one-to-one pairing of same-type phases -> squared composition errors"""
    err = []
    for ph in {p for p, _ in meas}:
        a = [x for p, x in meas if p == ph]
        b = [c[1] for c in calc if c[0] == ph]
        if a and b:
            n = min(len(a), len(b))
            best = min((sum(((a[i] - b[j]) ** 2).sum() for i, j in zip(ia, ib)) for ia in itertools.permutations(range(len(a)), n)
                        for ib in itertools.combinations(range(len(b)), n)))
            err.append((best, 3 * n))
    return err


def score(name, verbose=False, text=None):
    db = Database.from_string(text or models.apply(models.MODELS[name]), fmt="tdb")
    lines, tot = [], {}
    for (sysn, al, T), d in load().items():
        c, _ = phases(db, [e.upper() for e in sysn.split("-")], d["x"], T)
        ok = sorted(p for p, _ in d["ph"]) == sorted(p[0] for p in c)
        t = tot.setdefault((sysn, T), [0, 0, 0.0, 0])
        t[0] += ok
        t[1] += 1
        for s, n in match(d["ph"], c):
            t[2] += s
            t[3] += n
        show = lambda L: " + ".join(p[0].split("_")[0] + "(" + "/".join(f"{z:.0f}" for z in p[1]) + ")" for p in L)
        lines.append(f"   {sysn} {al:>3s} {T} {'ok ' if ok else 'MISS'} measured {show(d['ph'])} | calc {show(c)}")
    head = f"{name:28s} " + "; ".join(f"{s} {T} K: {a}/{b} phase sets, rms {np.sqrt(q / max(n, 1)):.1f} at.%" for (s, T), (a, b, q, n) in tot.items())
    return head, lines


if __name__ == "__main__":
    names = sys.argv[1:] or list(models.MODELS)
    with Pool(4) as p:
        for h, l in p.imap(score, names):
            print(h)
            print("\n".join(l))
