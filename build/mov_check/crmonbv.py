"""
CrMoNbV: phases, and how far C15 is from stable, in an RHEA9 variant.  python crmonbv.py DB.tdb

Shortfall = min over C15 compositions of G(C15) - sum(mu_i x_i), with mu from the bcc equilibrium (J per mol of atoms). Negative = C15 forms.
Measured (Feng et al. 2021): bcc + C15 at 1373 and 1473 K, single bcc at 1673 K.
"""
import os
import sys

import numpy as np
from pycalphad import Database, calculate, variables as v

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vzr_ternary"))
from score_tielines import phases  # noqa: E402

E = ["CR", "MO", "NB", "V"]
db = Database(sys.argv[1])
for T in (1373, 1473, 1673):
    p, mu = phases(db, E, (1.001, 1, 1, .999), T)
    print(f"{T} K: " + " + ".join(f"{q[0]} {np.round(q[1], 1).tolist()} ({q[2]:.2f})" for q in p))
    c = calculate(db, E + ["VA"], "C15_LAVES", T=T, P=101325, N=1, pdens=20000)
    x = c.X.values.reshape(-1, 4)
    d = c.GM.values.reshape(-1) - x @ np.ravel(mu)
    i = int(np.nanargmin(d))
    print(f"       C15 shortfall {d[i]:.0f} J/mol at {np.round(100 * x[i], 1).tolist()} (Cr, Mo, Nb, V)")
