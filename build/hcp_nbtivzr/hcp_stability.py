"""Is the hcp phase reported in annealed Nb-Ti-V-Zr alloys an equilibrium phase of the four metals?
    python hcp_stability.py      (a few seconds)   -> hcp_stability.csv, printed tables

1. Each measured hcp composition: hcp - bcc Gibbs energy at the anneal temperature, T0(bcc/hcp), and the temperature
   where hcp first appears at that composition (beta transus).
2. Solubility of Nb and V in hcp Ti and Zr in the binaries (maximum over T), and the Ti-Zr transus minimum.
3. The hcp Gibbs energy decrease that would be needed to put the measured hcp phase on the tangent plane, and the
   ternary interaction parameters this corresponds to."""
import csv
import os
import sys
import warnings
import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "vzr_ternary"))
from score_tielines import phases  # noqa: E402
db = Database(os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb"))
E4 = ["NB", "TI", "V", "ZR"]
# name, T, overall alloy, measured hcp (Nb, Ti, V, Zr at.%)
DATA = [("NbTiVZr0.5, King", 973, (2, 2, 2, 1), (12.8, 40.2, 15.7, 31.3)), ("NbTiVZr, King", 973, (1, 1, 1, 1), (13.2, 43.4, 13.7, 29.8)),
        ("NbTiVZr2, King", 973, (1, 1, 1, 2), (13.3, 42.5, 11.5, 32.7)),
        ("NbTiVZr, Yurchenko", 1073, (1, 1, 1, 1), (9.3, 7.5, 12.3, 70.9)), ("NbTiVZr, Yurchenko", 1273, (1, 1, 1, 1), (7.5, 10.4, 2.2, 79.9))]


def gm(ph, els, x, T):
    x = np.array(x, float) / sum(x)
    return calculate(db, els + ["VA"], ph, T=T, P=101325, N=1, points=np.array([list(x) + [1.0]])).GM.values.squeeze()


def hcp_first(els, x, hi=1200, lo=300):
    """highest T with hcp in the equilibrium (bcc + hcp + C15 allowed), 10 K scan"""
    for T in range(hi, lo, -10):
        if any(p[0] == "HCP_A3" for p in phases(db, els, x, T)[0]):
            return T
    return None


rows = []
Ts = np.arange(300, 1301, 5.0)
for name, T, alloy, h in DATA:
    d = gm("HCP_A3", E4, h, Ts) - gm("BCC_A2", E4, h, Ts)
    T0 = Ts[d < 0].max() if (d < 0).any() else None
    P, mu = phases(db, E4, alloy, T)[:2]
    x = np.array(h) / sum(h)
    xl = x[0] * x[1] * x[3], x[1] * x[2] * x[3]
    dG = float(np.interp(T, Ts, d))
    tr = hcp_first(E4, h)
    rows.append([name, T, "/".join(map(str, h)), round(dG / 1e3, 2), T0, tr, round(-dG / xl[0] / 1e3), round(-dG / xl[1] / 1e3)])
print("measured hcp phase | T | Nb/Ti/V/Zr | G(hcp)-G(bcc) kJ/mol | T0 | hcp first appears | L(hcp,Nb,Ti,Zr) or L(hcp,Ti,V,Zr) needed only to match bcc, kJ/mol")
for r in rows:
    print(*r, sep=" | ")
with open(os.path.join(HERE, "hcp_stability.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("phase T_K hcp_Nb_Ti_V_Zr G_hcp_minus_bcc_kJ T0_K hcp_first_K L_NbTiZr_needed_kJ L_TiVZr_needed_kJ".split())
    w.writerows(rows)

print("\nmaximum solubility in hcp (binaries, RHEA9)")
for base, s in (("TI", "NB"), ("TI", "V"), ("ZR", "NB"), ("ZR", "V")):
    best = (0, 0)
    els = sorted([base, s])
    for T in range(600, 1160, 20):
        eq = equilibrium(db, els + ["VA"], ["BCC_A2", "HCP_A3", "C15_LAVES"], {v.X(s): (0.002, 0.12, 0.002), v.T: T, v.P: 101325, v.N: 1})
        ph, X = eq.Phase.values.squeeze(), eq.X.sel(component=s).values.squeeze()
        a = X[ph == "HCP_A3"]
        if len(a) and np.nanmax(a) > best[0]:
            best = (float(np.nanmax(a)), T)
    print(f"  {s} in {base}: {100 * best[0]:.1f} at.% at {best[1]} K")
tr = {z: hcp_first(["TI", "ZR"], (100 - z, z)) for z in (30, 40, 50, 60, 70)}
print("  Ti-Zr: hcp first appears at", tr)
