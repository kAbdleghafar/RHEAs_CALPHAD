"""RHEA9 with trial Laves parameters for Cr-Nb-V in place of the adopted ones; equilibrium helper."""
import os
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
SOLIDS = ["BCC_A2", "C14_LAVES", "C15_LAVES"]


def text(a15=0, b15=0, a14=0, b14=0, l1=0, bcc=0):
    """L(C15,CR,V:NB;0) = a15 + b15 T, L(C14,CR,V:NB;0) = a14 + b14 T, asymmetry l1 for both, L(BCC,CR,NB,V)."""
    out = []
    for ph, a, b in (("C15_LAVES", a15, b15), ("C14_LAVES", a14, b14)):
        if a or b:
            out.append(f"PARAMETER L({ph},CR,V:NB;0) 298.15 {a:+.1f}{b:+.4f}*T; 6000 N !")
        if l1:
            out.append(f"PARAMETER L({ph},CR,V:NB;1) 298.15 {l1:+.1f}; 6000 N !")
    if bcc:
        out.append(f"PARAMETER L(BCC_A2,CR,NB,V:VA;0) 298.15 {bcc:+.1f}; 6000 N !")
    return "\n".join(out)


def base():
    """RHEA9 without the Cr,V:Nb interactions, which were adopted from this fit."""
    return "\n".join(l for l in open(TDB).read().split("\n") if not l.startswith(("PARAMETER L(C15_LAVES,CR,V:NB;", "PARAMETER L(C14_LAVES,CR,V:NB;")))


def database(**k):
    return Database(base() + "\n" + text(**k) + "\n")


def eq(db, x, T, phases=SOLIDS):
    """x = (Cr, Nb, V) in at.%; list of (phase, fraction, Cr, Nb, V)."""
    s = sum(x)
    r = equilibrium(db, ["CR", "NB", "V", "VA"], phases, {v.T: T, v.P: 101325, v.N: 1, v.X("NB"): x[1] / s, v.X("V"): x[2] / s},
                    calc_opts={"pdens": 500})
    ph = r.Phase.values.squeeze(); f = r.NP.values.squeeze(); X = r.X.values.squeeze()
    out = []
    for p, n, c in zip(ph, f, X):
        if p and n > 1e-6:
            for o in out:
                if o[0] == p and np.abs(np.array(o[2:]) - 100 * c).max() < 0.5:
                    o[1] += n
                    break
            else:
                out.append([p, float(n), *(100 * c)])
    return out
