"""
Fast fit of a few ternary parameters to the measured tie-lines.   python fit.py nb|ti DB.tdb "NAME=VALUE ..." [free NAME ...]
Every phase is sampled once per temperature; the energy of each point is linear in the parameters, and the equilibrium of an alloy is a linear program over the points.
Residual of a measured phase: energy of the phase at its measured composition above the calculated tangent plane, kJ/mol of atoms (0 when phase and composition agree with the calculation; scale 0.3).
Parameters are ADDED to the database.  bcc0/1/2: ternary L orders of bcc (Al, Nb or Ti, Zr); bccA: all three alike;  hcp0/1/2;  d88: G(Al:X:Zr) of AL3M5_D88 per formula (8 atoms), d88s: the same times T/1000, d88L: L(Al:X,Zr:Zr);
c14: L(Al,X:Zr), c14s: the same times T/1000, c14b: L(Al:X,Zr) of C14 (J per formula); tial: L(Al:X,Zr) of TiAl; ti3al: L(Al:X,Zr) of Ti3Al; sig: G shift of sigma per mole of Zr atoms.
"""
import os
import sys
import warnings

import numpy as np
from pycalphad import Database, calculate
from scipy.optimize import least_squares, linprog

import check as ck

warnings.filterwarnings("ignore")
SYS = sys.argv[1]
db = Database(sys.argv[2])
val = dict(q.split("=") for q in sys.argv[3].split())
val = {k: float(x) for k, x in val.items()}
free = sys.argv[5:]
X = ck.X.upper()
COMPS = ["AL", X, "ZR", "VA"]
EL = ["AL", X, "ZR"]
PH = [p for p in db.phases if p not in ("A2_BCC", "BCC_A2", "LIQUID") and all({q.name for q in c} & set(COMPS) for c in db.phases[p].constituents)]
data = ck.read()
NAMES = ["bcc0", "bcc1", "bcc2", "hcp0", "hcp1", "hcp2", "d88", "d88s", "c14", "c14b", "tial", "ti3al", "sig", "d88L", "bccA", "c14s"]


def sample(T):
    G, C, F, L = [], [], [], []
    for p in PH:
        n = {"B2_BCC": 60000, "SIGMA_D8B": 60000}.get(p, 15000)
        kw = {}
        if p == "SIGMA_D8B" and SYS == "nb":                  # order close to Al : Nb,Zr : Nb,Zr, where the measured sigma is
            u, m = np.random.default_rng(1), 60000
            y1, y2, y3 = np.empty((m, 3)), np.empty((m, 2)), np.empty((m, 3))
            for y, i in ((y1, 0), (y3, 1)):
                a, z = .4 * u.random(m)**2, u.random(m) * (.4 if i == 0 else .6)
                y[:, 0], y[:, 1], y[:, 2] = (1 - a, a * (1 - z), a * z) if i == 0 else (a, (1 - a) * (1 - z), (1 - a) * z)
            y2[:, 0] = u.random(m)
            y2[:, 1] = 1 - y2[:, 0]
            kw = {"points": np.hstack([y1, y2, y3])}
        cons = [sorted(q.name for q in c if q.name in COMPS) for c in db.phases[p].constituents]
        if p in ("C14_LAVES", "ALTI_L10", "ALTI3_D019", "AL3M_D022", "ALM3_A15"):        # order close to Al : metals; a third of the points in the rest of the range
            u, m = np.random.default_rng(1), 40000
            Yp = []
            for i, c in enumerate(cons):
                z, a = u.dirichlet(np.ones(len(c)), m), .5 * u.random(m)**2
                h = np.array([(e == "AL") == (i == 0) for e in c])
                maj, mnr = z * h, z * ~h
                q = maj / maj.sum(1, keepdims=True) * (1 - a[:, None]) + (mnr / mnr.sum(1, keepdims=True) * a[:, None] if (~h).any() else 0)
                q /= q.sum(1, keepdims=True)
                q[::3] = z[::3]
                Yp.append(q)
            kw = {"points": np.hstack(Yp)}
        r = calculate(db, COMPS, p, T=T, P=101325, N=1, pdens=n, output="GM", **kw)
        els = [str(q) for q in r.component.values]
        x = r.X.values.reshape(-1, len(els))[:, [els.index(e) for e in EL]]
        g = r.GM.values.ravel() / 1000
        y = r.Y.values.reshape(len(g), -1)
        ok = np.isfinite(g)
        x, g, y = x[ok], g[ok], y[ok]
        f = np.zeros((len(g), len(NAMES)))
        cons = [sorted(q.name for q in c if q.name in COMPS) for c in db.phases[p].constituents]
        off = np.cumsum([0] + [len(c) for c in cons])

        def Y(s, e):
            return y[:, off[s] + cons[s].index(e)] if e in cons[s] else np.zeros(len(g))
        if p in ("B2_BCC", "HCP_A3"):
            for o in range(3):
                f[:, 14] += (p == "B2_BCC") * x.prod(1) * x[:, o] / 1000
                f[:, (0 if p == "B2_BCC" else 3) + o] = x.prod(1) * x[:, o] / 1000
        if p == "AL3M5_D88":
            f[:, 6] = Y(1, X) * Y(2, "ZR") / 8000
            f[:, 7] = f[:, 6] * T / 1000
            f[:, 13] = Y(1, X) * Y(1, "ZR") * Y(2, "ZR") / 8000
        if p == "C14_LAVES":
            f[:, 8] = Y(0, "AL") * Y(0, X) * Y(1, "ZR") / 3000
            f[:, 9] = Y(0, "AL") * Y(1, X) * Y(1, "ZR") / 3000
            f[:, 15] = f[:, 8] * T / 1000
        if p == "ALTI_L10":
            f[:, 10] = Y(0, "AL") * Y(1, X) * Y(1, "ZR") / 2000
        if p == "ALTI3_D019":
            f[:, 11] = Y(0, "AL") * Y(1, X) * Y(1, "ZR") / 4000
        if p == "SIGMA_D8B":
            f[:, 12] = x[:, 2] / 1000
        G.append(g), C.append(x), F.append(f), L.append(np.full(len(g), PH.index(p)))
    return tuple(np.concatenate(q) for q in (G, C, F, L))


pts = {T: sample(T) for T in sorted({k[1] for k in data})}
INV = {}
for p in PH:
    INV.setdefault(ck.NAME.get(p, p), []).append(PH.index(p))
near = {}
for k, (x, meas) in data.items():
    g, c, f, l = pts[k[1]]
    for j, (p, m) in enumerate(meas):
        if m[0] is None:
            continue
        m = np.array(m) / sum(m)
        idx = np.where(np.isin(l, INV[p]))[0]
        d = abs(c[idx] - m).max(1)
        near[k, j] = idx[d <= max(.008, np.sort(d)[min(15, len(d) - 1)])], m


def evaluate(v, show=False):
    w = np.array([v.get(n, 0.) for n in NAMES])
    res, good = [], 0
    for T, (g, c, f, l) in pts.items():
        e = g + f @ w
        # keep only points near the hull: cheap prefilter with a coarse set of planes
        for k in [q for q in data if q[1] == T]:
            x = np.array(list(data[k][0].values()))
            x = x / x.sum()
            mu, act = plane(e, c, x)
            r = []
            for j, (p, m) in enumerate(data[k][1]):
                if (k, j) in near:
                    i, m = near[k, j]
                    r.append(max(0., (e[i] - c[i] @ mu).min()))
            res += r
            if show:
                q = {}
                for i, n in act:
                    q.setdefault(PH[l[i]], []).append((n, c[i]))
                s = " + ".join(f"{ck.NAME.get(p, p)} {100 * sum(n for n, _ in z):.0f}% " + "/".join(f"{100 * t:.0f}" for t in sum(n * a for n, a in z) / sum(n for n, _ in z)) for p, z in q.items())
                ok = sorted({a[0] for a in data[k][1]}) == sorted({ck.NAME.get(p, p) for p in q})
                good += ok
                print(f"{int(ok)} {T} {k[0]:>3s} | " + " + ".join(f"{a} {'/'.join('-' if z is None else f'{z:.0f}' for z in b)}" for a, b in data[k][1]) + " | " + " ".join(f"{q:.2f}" for q in r) + " | " + s)
    if show:
        print("phase sets right:", good, "mean residual", round(float(np.mean(res)), 3))
    return np.array(res)


def plane(e, c, x):
    """column generation: linear program on a growing subset"""
    key = id(c)
    act = CACHE.get((key, tuple(x)))
    if act is None:
        act = np.argsort(e - c @ np.linalg.lstsq(c[::50], e[::50], rcond=None)[0])[:300]
        corner = [np.argmax(c[:, j]) for j in range(3)]
        act = np.unique(np.concatenate([act, corner]))
    for _ in range(60):
        r = linprog(e[act], A_eq=c[act].T, b_eq=x, method="highs")
        mu = r.eqlin.marginals
        d = e - c @ mu
        if d.min() > -1e-4:
            break
        act = np.unique(np.concatenate([act[(r.x > 0) | (d[act] < 2)], np.argsort(d)[:150]]))
    CACHE[key, tuple(x)] = act
    return mu, [(act[i], r.x[i]) for i in np.where(r.x > 1e-3)[0]]


CACHE = {}
if free:
    SC = {"d88s": 5000., "sig": 3000.}
    x0 = np.array([val.get(n, 0.) for n in free])
    s = np.array([SC.get(n, 20000.) for n in free])
    pr = float(os.environ.get("PRIOR", .02))

    def fun(z):
        r = evaluate({**val, **dict(zip(free, z * s))})
        return np.concatenate([np.minimum(r, 3) / .3, pr * z * np.sqrt(len(r))])
    o = least_squares(fun, x0 / s, diff_step=.05, x_scale=1., max_nfev=int(os.environ.get("NFEV", 25)))
    val.update(dict(zip(free, np.round(o.x * s, 1))))
    print("fitted", " ".join(f"{k}={x}" for k, x in val.items()), "cost", round(2 * o.cost, 2))
evaluate(val, True)
