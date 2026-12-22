"""
Can the DFT mixing enthalpy and the measured bcc gap of Ti-W both be right?

    python dft_tiw.py SGTE_DATASET_DIR > dft_tiw.txt

DFT: Angqvist et al., Phys. Rev. Materials 3 (2019) 073605 (arXiv:1904.04814), cluster expansion + Monte Carlo, bcc mixing energy at 1600 K read from Fig. 4a
(about 1 meV/atom). It refers to static bcc Ti, which is unstable. Their molecular dynamics puts real bcc Ti 56.1 meV/atom lower, fading out as (1 - 2x)^3 up to
x(W) = 0.5 (their Eq. 6, an assumption). "Corrected" = with this term, relative to real bcc Ti, comparable with the SGTE bcc Ti of an assessment.
Fits: bcc enthalpy fixed, entropy terms L0, L1 (and L2) of the bcc and two liquid terms fitted to Rudy's gap (top 1250 C near 33 % W; 20-50 % at 1125 C, read from the dashed curve)
and solidus; the liquidus must not be below the collapse points.
The fits here use entropy terms constant in T. TiW-25Spi (Spitaler & Romaner 2025) fits DFT and experiment together with additional T^2 terms.
"""
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
from pycalphad import Database, calculate
from scipy.optimize import brentq, fsolve, least_squares

from compare_tiw import COL, DRAWN, ONE, SETS, SOL, TWO, X, gm, path

warnings.filterwarnings("ignore")
R, F = 8.314462, 96.485
C = np.array([.05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .6, .65, .7, .75, .8, .85, .9, .95])
E = np.array([-21.6, -36.3, -46.4, -52.5, -56.3, -58.8, -61.0, -63.6, -66.4, -70.2, -78.7, -83.0, -86.1, -87.4, -84.7, -76.5, -59.8, -34.4]) * F
HC = E - 56.1 * F * np.where(C < .5, (1 - 2 * C) ** 3, 0) + 56.1 * F * (1 - C)
P = lambda x, n: np.array([x * (1 - x) * (1 - 2 * x) ** k for k in range(n)]).T  # noqa: E731   L_k multiplies (xTi - xW)^k
HL = np.linalg.lstsq(P(C, 4), HC, rcond=None)[0]
db = Database(os.path.join(sys.argv[1], "TiW-96Jon-LB.tdb"))
TT = np.arange(1500., 3801., 20)
FUS = []
for el in ("TI", "W"):
    g = {p: calculate(db, [el, "VA"], p, T=TT, P=101325, N=1).GM.values.reshape(len(TT), -1)[:, 0] for p in ("LIQUID", "BCC_A2")}
    FUS.append(np.polyfit(TT / 1e3, g["LIQUID"] - g["BCC_A2"], 6))
TM = [brentq(lambda t: np.polyval(q, t / 1e3), a, b) for q, a, b in ((FUS[0], 1800, 2100), (FUS[1], 3500, 3790))]


def mu(L, x, T):
    """(Ti, W) chemical potentials relative to the pure bcc or liquid elements"""
    L = np.asarray(L, float)
    d, w, k = 1 - 2 * x, x * (1 - x), np.arange(len(L))
    s0, s1 = (L * d ** k).sum(), (L[1:] * k[1:] * d ** (k[1:] - 1)).sum()
    g, sl = w * s0, d * s0 - 2 * w * s1
    return np.array([g - x * sl + R * T * np.log(1 - x), g + (1 - x) * sl + R * T * np.log(x)])


def curv(L, x, T, h=1e-3):
    f = lambda y: mu(L, y, T)[1] - mu(L, y, T)[0]  # noqa: E731
    return (f(x + h) - f(x - h)) / (2 * h), (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def tie(bcc, liq, x, solid):
    """temperature and partner composition at which bcc (solid) or liquid of composition x is in bcc/liquid equilibrium"""
    fus = lambda T: np.array([np.polyval(q, T / 1e3) for q in FUS])  # noqa: E731

    def f(u):
        T, y = 1e3 * u[0], 1 / (1 + np.exp(-u[1]))
        a, b = (x, y) if solid else (y, x)
        return (mu(liq, b, T) + fus(T) - mu(bcc(T), a, T)) / 1e3
    best = None
    for y0 in (.02, .1, .3, .6, .9):
        for t0 in (.15, .5, .85):
            u, _, ok, _ = fsolve(f, [(TM[0] + t0 * (TM[1] - TM[0])) / 1e3, np.log(y0 / (1 - y0))], full_output=True)
            y = 1 / (1 + np.exp(-u[1]))
            if ok == 1 and (y < x - 1e-3 if solid else y > x + 1e-3) and TM[0] - 100 < 1e3 * u[0] < TM[1] + 20 and (best is None or (u[0] < best) == solid):
                best = u[0]
    return 1e3 * best if best else np.nan


def fit(H, ns, gapw=1., label="", drawn=False, short=False):
    n = max(len(H), ns)
    H = np.r_[H, np.zeros(n - len(H))]
    bcc = lambda p: (lambda T: H + np.r_[p[:ns], np.zeros(n - ns)] * T)  # noqa: E731

    def res(p):
        b = bcc(p)
        c2, c3 = curv(b(1523.), .33, 1523.)
        m = mu(b(1398.), .20, 1398.) - mu(b(1398.), .50, 1398.)
        r = [gapw * c2 / 2000, gapw * c3 / 2e4, *(gapw * m / 100)]
        l = 1e3 * p[ns:]
        ts = np.array([tie(b, l, x / 100, True) for x, _ in SOL[1:]])
        tl = np.array([tie(b, l, x / 100, False) for x, _ in COL])
        ds = np.nan_to_num(ts - 273 - np.array([t for _, t in SOL[1:]]), nan=300.)
        dl = np.minimum(np.nan_to_num(tl - 273 - np.array([t for _, t in COL]), nan=-300.), 0)
        if drawn:   # Rudy's dashed liquidus as a target too
            td = np.array([tie(b, l, x / 100, False) for x, _ in DRAWN])
            dl = np.r_[dl, np.nan_to_num(td - 273 - np.array([t for _, t in DRAWN]), nan=-300.)]
        return np.r_[r, ds / 30, dl / 60]
    st = [[2.] + [0.] * (ns - 1) + [-10., 5.], [8.] + [0.] * (ns - 1) + [5., 0.], [15.] + [-5.] * (ns - 1) + [25., 0.]]
    r = min((least_squares(res, x0, x_scale=[5.] * ns + [10., 10.], diff_step=.02, max_nfev=12) for x0 in st), key=lambda q: q.cost)
    p, b = r.x, bcc(r.x)
    k = np.arange(n)
    sx = lambda x: -(x * (1 - x) * (p[:ns] * (1 - 2 * x) ** k[:ns]).sum())  # noqa: E731
    sid = lambda x: -R * (x * np.log(x) + (1 - x) * np.log(1 - x))  # noqa: E731
    gx = lambda x, T: x * (1 - x) * (b(T) * (1 - 2 * x) ** k).sum() / 1e3  # noqa: E731
    G = lambda T: np.array([1e3 * gx(x, T) - T * sid(x) for x in X])  # noqa: E731

    def gap(T):
        g, h = G(T), []
        for i in range(len(X)):
            while len(h) > 1 and (g[h[-1]] - g[h[-2]]) * (X[i] - X[h[-2]]) >= (g[i] - g[h[-2]]) * (X[h[-1]] - X[h[-2]]):
                h.pop()
            h.append(i)
        w = max(zip(h, h[1:]), key=lambda q: q[1] - q[0])
        return (100 * X[w[0]], 100 * X[w[1]]) if w[1] - w[0] > 4 else None
    ok = [((g := gap(T + 273.)) is not None and g[0] < x < g[1]) == two for s, two in ((TWO, True), (ONE, False)) for x, T in s]
    f = res(p)
    if short:
        g = gap(1125 + 273.)
        q = max([T for T in range(1000, 2000, 10) if gap(T)] or [0]) - 273
        return dict(solidus=30 * np.sqrt((f[4:4 + len(SOL) - 1] ** 2).mean()), collapse=60 * f[4 + len(SOL) - 1:4 + len(SOL) - 1 + len(COL)].min(), drawn=60 * np.sqrt((f[-len(DRAWN):] ** 2).mean()), top=q,
                    gap=tuple(round(v) for v in g) if g else None, points=sum(ok), left=[sid(x) + sx(x) for x in (.25, .5, .75)], gex=[gx(x, 1473.) for x in (.25, .5, .75)], bcc=(H, p[:ns]), liq=p[ns:], cost=r.cost)
    out = [f"\n{label}: bcc L = " + ", ".join(f"{a:.0f}{q:+.2f} T" for a, q in zip(H, np.r_[p[:ns], np.zeros(n - ns)])) + f"; liquid {p[ns]:.1f}, {p[ns + 1]:.1f} kJ/mol"]
    out.append(f"  solidus rms {30 * np.sqrt((f[4:4 + len(SOL) - 1] ** 2).mean()):.0f} K; worst liquidus below collapse {60 * f[4 + len(SOL) - 1:4 + len(SOL) - 1 + len(COL)].min():.0f} K; gap points right {sum(ok)}/10")
    out.append("  gap (at.% W): " + str({T: tuple(round(q) for q in gap(T + 273.)) if gap(T + 273.) else "none" for T in (500, 742, 1000, 1125, 1200, 1250, 1300, 1500)}) + " deg C")
    out.append("  mixing entropy left at x(W) = .25/.5/.75: " + " ".join(f"{sid(x) + sx(x):.1f}" for x in (.25, .5, .75)) + " (ideal 4.7 5.8 4.7) J/mol/K;  Gex at 1473 K: " + " ".join(f"{gx(x, 1473.):.1f}" for x in (.25, .5, .75)) + " kJ/mol")
    return "\n".join(out)


if __name__ == "__main__":
    i = [249, 499, 749]
    print("bcc mixing enthalpy at x(W) = .25 / .5 / .75, kJ/mol")
    for n, h in (("DFT, relative to static bcc Ti (1600 K)", E), ("DFT, corrected to real bcc Ti", HC)):
        print(f"  {n:42s}" + " ".join(f"{np.interp(c, C, h) / 1e3:6.1f}" for c in (.25, .5, .75)))
    for n in SETS:
        d = Database(path(n))
        h = gm(d, 1500, "HM_MIX")
        print(f"  {n:42s}" + " ".join(f"{h[k] / 1e3:6.1f}" for k in i) + f"   rms against corrected DFT {np.sqrt(((np.interp(C, X, h) - HC) ** 2).mean()) / 1e3:.1f}")
    print("  corrected DFT as Redlich-Kister L0..L3:", HL.round().tolist(), " rms", round(float(np.sqrt(((P(C, 4) @ HL - HC) ** 2).mean()))), "J/mol")
    x, h, id_ = X, P(X, 4) @ HL, R * (X * np.log(X) + (1 - X) * np.log(1 - X))
    top = [T for T in range(700, 1900, 10) if (np.diff(h + T * id_, 2) < 0).any()]
    k = np.argmin(np.diff(h + max(top) * id_, 2))
    print(f"  with ideal entropy only this gives a bcc gap up to {max(top)} K at {100 * X[k + 1]:.0f} at.% W (paper: 1360 K, 39 %; Rudy: about 1523 K, 33 %)")
    J = [(HL, 1, 1., "A. corrected DFT, one entropy term"), (HL, 2, 1., "B. corrected DFT, two entropy terms"), (HL, 3, 1., "C. corrected DFT, three entropy terms"),
         ([4313, 9768], 2, 1., "D. check: enthalpy of 96Jon, two entropy terms"), ([-10853, 30186, -9019], 2, 1., "E. check: enthalpy of 93Jon, two entropy terms")]
    with Pool(4) as pool:
        print("\n".join(pool.starmap(fit, J, chunksize=1)))
