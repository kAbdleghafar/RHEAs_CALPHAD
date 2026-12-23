"""Fit L(C15,CR,V:NB) to the five tie-lines at 1623 K; test on the 128 alloys at 1273 and 1173 K -> fit.csv, output fit.txt.

rms (at.%) over the compositions of C15 and bcc of the five tie-lines, calculated at the midpoint of each measured
tie-line (two nominal compositions lie at the edge of the C15 field, where the bcc phase appears and disappears with
small changes). A phase that is missing is counted with its distance taken from the phase that is there. C14 gets the same parameter: no data
for it at these temperatures, and it is not stable there."""
import itertools
import os
from multiprocessing import Pool

import numpy as np
import pandas as pd

import model as m

tie = pd.read_csv(os.path.join(m.HERE, "tielines.csv"))
al = pd.read_csv(os.path.join(m.HERE, "alloys.csv"))


def rms(k, db=None, detail=False):
    db = db or m.database(**k)
    d, miss = [], 0
    for r in tie.itertuples():
        e = m.eq(db, ((r.Cr_C15 + r.Cr_bcc) / 2, (r.Nb_C15 + r.Nb_bcc) / 2, (r.V_C15 + r.V_bcc) / 2), r.T_K)
        for ph, ref in (("C15_LAVES", (r.Cr_C15, r.Nb_C15, r.V_C15)), ("BCC_A2", (r.Cr_bcc, r.Nb_bcc, r.V_bcc))):
            c = [q for q in e if q[0] == ph]
            miss += not c
            q = min(c or e, key=lambda q: np.abs(np.array(q[2:]) - ref).sum())
            d.append(np.array(q[2:]) - ref)
    d = np.array(d)
    return (float(np.sqrt((d ** 2).mean())), miss, d) if detail else (float(np.sqrt((d ** 2).mean())), miss)


def alloys(k, db=None):
    db = db or m.database(**k)
    out = []
    for r in al.itertuples():
        e = m.eq(db, (r.Cr, r.Nb, r.V), r.T_K)
        out.append(sum(q[1] for q in e if "LAVES" in q[0]) > 0.01)
    return np.array(out)


def job(j):
    a, l1, bcc, test = j
    k = dict(a15=a, a14=a, l1=l1, bcc=bcc)
    db = m.database(**k)
    r = dict(L0=a, L1=l1, bcc=bcc, rms=round(rms(k, db)[0], 2), missing=rms(k, db)[1])
    if test:
        p = alloys(k, db)
        for T in (1273, 1173):
            q = al.T_K == T
            r[f"laves_{T}"] = f"{(p & (al.laves == 1) & q).sum()}/{((al.laves == 1) & q).sum()}"
            r[f"bcc_{T}"] = f"{(~p & (al.laves == 0) & q).sum()}/{((al.laves == 0) & q).sum()}"
    return r


if __name__ == "__main__":
    jobs = [(a, 0, 0, True) for a in (0, -20000, -40000, -50000, -60000, -70000, -80000, -90000, -100000)]
    jobs += [(a, 0, 0, False) for a in (-55000, -65000, -75000, -85000)]
    jobs += [(a, l, 0, False) for a, l in itertools.product((-60000, -70000, -80000, -90000), (-20000, 20000))]
    jobs += [(a, 0, b, False) for a, b in itertools.product((-40000, -50000, -60000, -70000), (-20000, 20000))]
    with Pool(4) as p:
        d = pd.DataFrame(p.map(job, jobs, chunksize=1))
    d.to_csv(os.path.join(m.HERE, "fit.csv"), index=False, lineterminator="\n")
    print(d.fillna("").to_string(index=False))
