"""
The V + W alloys of the annealed benchmark in an RHEA9 variant: phases, and how far C15 is from stable.  python crtavw.py DB.tdb

Measured (Waseem et al. 2018, sintered at 1773 K): bcc + Laves in the three Cr-Ta-V-W alloys. W52Ta43V5 at 2073 K: single bcc.
The bcc phases come from a global minimisation over sampled compositions (linear programme, refined twice): a single pycalphad equilibrium
can miss a bcc split worth only tens of J/mol. "gain" = energy gained by splitting.
Shortfall = min over C15 compositions of G(C15) - sum(mu_i x_i), J per mol of atoms. Negative = C15 forms.
"""
import sys

import numpy as np
from pycalphad import Database, calculate
from scipy.optimize import linprog

db = Database(sys.argv[1])
rng = np.random.default_rng(0)


def bcc(E, x, T):
    """bcc phases as (composition, fraction), chemical potentials, energy gained by splitting"""
    n = len(E)
    x = np.array(x, float) / sum(x)
    P = np.vstack([x, rng.dirichlet(np.ones(n) * 1.2, 40000)])
    for width in (.03, .008, None):
        G = calculate(db, E + ["VA"], "BCC_A2", T=T, P=101325, N=1, points=np.c_[P, np.ones(len(P))]).GM.values.ravel()
        r = linprog(G, A_eq=P.T, b_eq=x, method="highs")
        k = np.flatnonzero(r.x > 1e-6)
        if width:
            P = np.vstack([x, P[k]] + [np.clip(rng.normal(P[i], width, (8000, n)), 1e-5, 1) for i in k])
            P /= P.sum(1, keepdims=True)
    out = []
    for i in k:                                  # merge neighbouring sample points of the same phase
        for q in out:
            if abs(q[0] - P[i]).max() < .03:
                q[0] = (q[0] * q[1] + P[i] * r.x[i]) / (q[1] + r.x[i])
                q[1] += r.x[i]
                break
        else:
            out.append([P[i], r.x[i]])
    return out, r.eqlin.marginals, G[0] - r.fun


for name, E, x, T in (("CrTaVW", ["CR", "TA", "V", "W"], (1.001, 1, 1, .999), 1773),
                      ("Cr24Ta24Ti4V24W24", ["CR", "TA", "TI", "V", "W"], (24, 24, 4, 24, 24), 1773),
                      ("Cr23Ta23Ti7V23W23", ["CR", "TA", "TI", "V", "W"], (23, 23, 7, 23, 23), 1773),
                      ("W52.3Ta42.7V5.0", ["TA", "V", "W"], (42.7, 5, 52.3), 2073)):
    p, mu, gain = bcc(E, x, T)
    print(f"{name} {T} K: " + " + ".join(f"bcc {np.round(100 * c, 1).tolist()} ({f:.2f})" for c, f in p) + f"; gain {gain:.0f} J/mol")
    c = calculate(db, E + ["VA"], "C15_LAVES", T=T, P=101325, N=1, pdens=4000)
    X = c.X.values.reshape(-1, len(E))
    d = c.GM.values.reshape(-1) - X @ np.ravel(mu)
    i = int(np.nanargmin(d))
    print(f"    C15 shortfall {d[i]:.0f} J/mol at {np.round(100 * X[i], 1).tolist()} {E}")
