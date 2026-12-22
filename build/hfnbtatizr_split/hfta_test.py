"""python hfta_test.py -> hfta_test.txt : spinodal of HfNbTaTiZr; Hf-Ta with a weaker bcc interaction; Nb-Ti-Zr gap at 973 K"""
import os
import sys
import numpy as np
from pycalphad import Database, equilibrium, variables as v
from bcc import HERE, TDB, R, Bcc
E = ["HF", "NB", "TA", "TI", "ZR"]
out = open(os.path.join(HERE, "hfta_test.txt"), "w")


def p(*a):
    print(*a, flush=True); print(*a, file=out, flush=True)


def spin(b, x, T):
    x = np.array(x, float) / sum(x)
    n, h = len(x), 1e-5
    H = np.array([(b.gd(x + h * e, T)[1] - b.gd(x - h * e, T)[1]) / (2 * h) for e in np.eye(n)])
    P = np.linalg.svd(np.ones((1, n)))[2][1:]
    return np.linalg.eigvalsh(P @ (H + H.T) / 2 @ P.T)[0]


b = Bcc(E)
lo, hi = 300., 1400.
while hi - lo > 1:
    m = (lo + hi) / 2
    lo, hi = (m, hi) if spin(b, [1] * 5, m) < 0 else (lo, m)
p(f"HfNbTaTiZr: spinodal {hi:.0f} K, solvus {b.solvus([1] * 5):.0f} K")
s = open(TDB).read()
old = "PARAMETER L(BCC_A2,HF,TA:VA;0) 0.01 22945.8;"
assert old in s
p("\nHf-Ta: bcc L0 shift | bcc gap top, K (bcc only) | stable phases on cooling at Hf = 35.6 at.% (monotectoid bcc) | hcp solvus at 30/50/62 Hf | HfNbTaTiZr solvus")
for d in (0, -1000, -2000, -3000, -4000, -6000, -8000, -10000):
    bb = Bcc(["HF", "TA"], {(("HF", "TA"), 0): (d, 0)})
    top = max(bb.solvus([z, 1 - z]) for z in np.arange(.3, .7, .05))
    db = Database(s.replace(old, f"PARAMETER L(BCC_A2,HF,TA:VA;0) 0.01 {22945.8 + d};"))
    Ts = np.arange(900, 1500, 20)
    e = equilibrium(db, ["HF", "TA", "VA"], ["BCC_A2", "HCP_A3"], {v.X("HF"): [.2, .3, .356, .5, .62], v.T: Ts, v.P: 101325, v.N: 1})
    ph = e.Phase.values.squeeze(); 
    if ph.shape[0] != len(Ts): ph = ph.transpose(1, 0, 2)
    lab = [["+".join(sorted(q for q in ph[i, j] if q)) for j in range(5)] for i in range(len(Ts))]
    hc = [int(max([T for T, l in zip(Ts, lab) if "HCP" in l[j]], default=0)) for j in (1, 3, 4)]
    stab = sorted({int(T) for T, l in zip(Ts, lab) for j in range(5) if l[j] == "BCC_A2+BCC_A2"})
    q = Bcc(E, {(("HF", "TA"), 0): (d, 0)}).solvus([1] * 5)
    p(f"{d / 1000:+5.0f} | {top:.0f} | stable bcc+bcc {stab[0] if stab else '-'}-{stab[-1] if stab else '-'} K | hcp up to {hc} K | {q:.0f}")
p("\nNb-Ti-Zr at 973 K: Ti content at which the bcc gap closes, for each Nb:Zr ratio (patent Fig. 7b: nose at Ti 21 if the axes are at.%, Ti 34 if wt.%)")
t = Bcc(["NB", "TI", "ZR"])
for r in np.arange(.1, 1, .1):
    c = next((z for z in np.arange(0, .7, .01) if t.second([r * (1 - z), z, (1 - r) * (1 - z)], 973)[0] == 0), None)
    p(f"Nb/(Nb+Zr) {r:.1f}: Ti {100 * c:.0f} at.% -> Nb {100 * r * (1 - c):.0f} Zr {100 * (1 - r) * (1 - c):.0f}")
