"""Shared helpers for the Ti-Nb-Ta ternary fit on the RHEA9 database."""
import os
import re

import numpy as np
from pycalphad import Database, equilibrium, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
TERN = ("NB", "TA", "TI")          # alphabetical, as in the TDB constituent array
COMPS = list(TERN) + ["VA"]
PHASES = ["BCC_A2", "HCP_A3", "LIQUID", "OMEGA_C32"]
NA = os.path.join(HERE, "na2001_823K.csv")
KEY = ",".join(TERN)


def tdb_text(L0=0.0, L1=None, L2=None, base=TDB):
    """RHEA9 (or another TDB) with a bcc Nb-Ta-Ti ternary. L0 alone: composition independent.
    L1/L2 given: Muggianu v_NB L0 + v_TA L1 + v_TI L2 (missing degrees are zero)."""
    with open(base) as f:
        txt = f.read()
    txt = re.sub(rf"PARAMETER L\(BCC_A2,{KEY}:VA;\d\).*?!\n", "", txt)
    terms = [L0] if (L1 is None and L2 is None) else [L0, L1 or 0.0, L2 or 0.0]
    for i, t in enumerate(terms):
        txt += f"PARAMETER L(BCC_A2,{KEY}:VA;{i}) 298.15 {t:+.1f}; 6000 N !\n"
    return txt


def db(**kw):
    return Database(tdb_text(**kw))


def phases_at(dbf, T, xnb, xta, pdens=500):
    eq = equilibrium(dbf, COMPS, PHASES, {v.T: T, v.P: 101325, v.N: 1, v.X("NB"): xnb, v.X("TA"): xta},
                     calc_opts={"pdens": pdens})
    ph, npf, X = eq.Phase.values.squeeze(), eq.NP.values.squeeze(), eq.X.values.squeeze()
    comps = list(eq.component.values)
    return [(str(p), float(f), {c: float(x[comps.index(c)]) for c in comps})
            for p, f, x in zip(ph, npf, X) if p and np.isfinite(f) and f > 1e-6]


def label(out):
    return "+".join(sorted(p for p, _, _ in out))


def bcc_boundary_s(dbf, T, r_nb, lo=0.05, hi=1.0, tol=1e-3):
    """Along the ray x_Nb = r s, x_Ta = (1-r) s (s = 1 - x_Ti), the s below which bcc stops being
    the only phase. Returns nan if single bcc everywhere on [lo, hi]."""
    def single(s):
        o = phases_at(dbf, T, max(r_nb * s, 1e-9), max((1 - r_nb) * s, 1e-9))
        return label(o) == "BCC_A2"
    if not single(hi - 1e-4):
        return hi
    if single(lo):
        return np.nan
    while hi - lo > tol:
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if not single(m) else (lo, m)
    return 0.5 * (lo + hi)
