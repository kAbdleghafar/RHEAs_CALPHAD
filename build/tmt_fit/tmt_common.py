"""Shared helpers for the Ti-Mo-Ta ternary fit (RHEA9 binaries)."""
import os
import re

import numpy as np
from pycalphad import Database, equilibrium, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
COMPS = ["TI", "MO", "TA", "VA"]
PHASES = ["BCC_A2", "HCP_A3", "LIQUID"]

# Nikitin & Mikheyev, Russ. Metall. (1971) 144, 873 K, read off Marker et al. (2018) Fig. 9b
# (vector figure, marker centres located to about +-0.001 in mole fraction).
NIKITIN = os.path.join(HERE, "nikitin1971_873K.csv")


def tdb_text(T0=0.0, T1=None, T2=None, T3=None):
    """RHEA9 with a bcc Ti-Mo-Ta ternary. T0 alone: composition-independent L0.
    T1..T3 (if given): Muggianu L0/L1/L2 multiplying v_MO, v_TA, v_TI."""
    with open(TDB) as f:
        txt = f.read()
    txt = re.sub(r"PARAMETER L\(BCC_A2,MO,TA,TI:VA;\d\).*?!\n", "", txt)
    if T1 is None:
        txt += f"PARAMETER L(BCC_A2,MO,TA,TI:VA;0) 298.15 {T0:+.1f}; 6000 N !\n"
    else:
        for i, t in enumerate((T1, T2, T3)):
            txt += f"PARAMETER L(BCC_A2,MO,TA,TI:VA;{i}) 298.15 {t:+.1f}; 6000 N !\n"
    return txt


def db(**kw):
    return Database(tdb_text(**kw))


def phases_at(dbf, T, xmo, xta, pdens=500):
    eq = equilibrium(dbf, COMPS, PHASES, {v.T: T, v.P: 101325, v.N: 1, v.X("MO"): xmo, v.X("TA"): xta},
                     calc_opts={"pdens": pdens})
    ph = eq.Phase.values.squeeze()
    npf = eq.NP.values.squeeze()
    X = eq.X.values.squeeze()  # vertex, component
    comps = list(eq.component.values)
    out = []
    for p, f, x in zip(ph, npf, X):
        if p and np.isfinite(f) and f > 1e-6:
            out.append((str(p), float(f), {c: float(x[comps.index(c)]) for c in comps}))
    return out


def label(out):
    names = sorted(p for p, _, _ in out)
    return "+".join(names)
