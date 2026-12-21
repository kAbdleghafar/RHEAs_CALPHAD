"""Published Nb-V-Zr and Ti-V-Zr phase data against RHEA9. Sources and limits: README.md.

    python compare_vzr.py            > compare_vzr_output.txt      (about 20 s)"""
import os
import sys
import warnings
import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
db = Database(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb"))
PH = ["BCC_A2", "HCP_A3", "C14_LAVES", "C15_LAVES", "C36_LAVES", "LIQUID"]


def eq(els, x, T, phases=PH):
    e = equilibrium(db, els + ["VA"], phases, {v.T: T, v.P: 101325, v.N: 1, **{v.X(a): b for a, b in zip(els[1:], x[1:])}})
    out = [(p, float(n), X) for p, n, X in zip(e.Phase.values.squeeze(), e.NP.values.squeeze(), e.X.values.squeeze()) if p and n > 1e-6]
    return out, e.MU.values.squeeze()


def show(els, out):
    return " + ".join(f"{100 * n:.0f}% {p} " + "".join(f"{a.title()}{100 * b:.0f}" for a, b in zip(els, X)) for p, n, X in out)


def above(els, ph, x, mu, T, pdens=3000):
    """Lowest G of ph at (or within 0.01 of) composition x, above the plane mu; kJ/mol."""
    if ph in ("BCC_A2", "HCP_A3"):
        g = float(calculate(db, els + ["VA"], ph, T=T, P=101325, N=1, points=np.array([list(x) + [1.0]])).GM.values.squeeze())
        return (g - x @ mu) / 1e3
    # Laves (A)2(B)1: scan every split of x over the two sublattices
    n = len(els)
    pts = []
    for y in simplex(n, 60):                       # y = small-site (multiplicity 1) fractions
        z = (3 * x - y) / 2
        if (z > -1e-9).all():
            pts.append(np.r_[np.clip(z, 1e-12, 1), np.clip(y, 1e-12, 1)])
    g = calculate(db, els + ["VA"], ph, T=T, P=101325, N=1, points=np.array(pts)).GM.values.squeeze()
    return (g.min() - x @ mu) / 1e3


def simplex(n, k):
    return np.array([(i, j, k - i - j) for i in range(k + 1) for j in range(k + 1 - i)]) / k


print("== 1. NbVZr annealed 72 h at 1373 K (Li et al. 2021): 28% bcc Nb46V12Zr42, 67% C14, 5% C15")
E = ["NB", "V", "ZR"]
T = 1373
x0 = np.array([1, 1, 1]) / 3
out, mu = eq(E, x0, T)
print("   RHEA9:", show(E, out))
print("   RHEA9 without Laves:", show(E, eq(E, x0, T, ["BCC_A2", "HCP_A3", "LIQUID"])[0]))
xb = np.array([.46, .12, .42])
xl = (x0 - .28 * xb) / .72
print("   Laves composition from mass balance: " + " ".join(f"{a.title()}{100 * b:.0f}" for a, b in zip(E, xl)))
print(f"   above the RHEA9 tangent plane: bcc {above(E, 'BCC_A2', xb, mu, T):+.2f}, C15 {above(E, 'C15_LAVES', xl, mu, T):+.2f} kJ/mol-atom")
print("   species of C14_LAVES in RHEA9:", [sorted(str(a) for a in s) for s in db.phases["C14_LAVES"].constituents])
# If the RHEA9 bcc is right, the Laves phase must lie on the plane tangent to the bcc at the measured bcc composition.
_, mb = eq(E, xb, T, ["BCC_A2"])
ref = np.array([float(calculate(db, [a, "VA"], p, T=T, P=101325, N=1).GM.values.min()) for a, p in zip(E, ("BCC_A2",) * 3)])   # G of each bcc element
print(f"   Laves energy needed at Nb28V42Zr30 (bcc elements): {(xl @ mb - xl @ ref) / 1e3:+.2f} kJ/mol-atom; "
      f"RHEA9 bcc there {float((above(E, 'BCC_A2', xl, ref * 0, T)) - xl @ ref / 1e3):+.2f}, RHEA9 C15 {above(E, 'C15_LAVES', xl, ref * 0, T) - xl @ ref / 1e3:+.2f}")

print("== 2. Nb-V-Zr at 1473 K (Sun et al. 2024, abstract): C15 dissolves up to 16.9 at.% Nb; C14 tau phase with 19.8-40.5 at.% Nb")
best = {}
for i in range(1, 20):
    for j in range(1, 20 - i):
        o, _ = eq(E, np.array([i, j, 20 - i - j]) / 20, 1473)
        for p, n, X in o:
            if "LAVES" in p:
                best[p] = max(best.get(p, 0), 100 * X[0])
print("   RHEA9, highest Nb in each Laves phase (at.%):", {str(p): round(float(b), 1) for p, b in best.items()} or "no Laves")
print("== 3. Ti-V-Zr invariants: see bcc_trials.py (first row = RHEA9)")
