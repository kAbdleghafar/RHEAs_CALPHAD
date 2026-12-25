"""
Equilibrium with a check for the global minimum.

pycalphad starts from sampled points; with six elements and an ordered bcc phase one run can end in a local minimum (energy too high, phases missing). robust_eq solves with several samplings, keeps the
lowest Gibbs energy, and then tests every phase against the chemical potentials: every phase that comes within 200 J/mol of stability is added and the search is repeated.

2026-12-24: the driving force used to be the best value of a coarse sample. For ordered phases (Al3M type D0_19: one site almost pure Al) the sample missed the minimum by up to 1100 J/mol, so that stable alpha2-Ti3Al was never tried.
Now the best points of the sample are refined (driving()). Results before this date were calculated with the old screening.

2026-12-25: robust_eq uses the search of ../../../calphad_screen.py (written for the app). The earlier version, now robust_eq_first, never tested the phases it already had, so it could miss an ordered
state or a second composition of bcc, and its refinement stopped too early. info["worst"] is the largest driving force of any phase against the result (J/mol of atoms); it should not be above 0.1.
What changed: "Better search" in ../README.md.
"""
import os
import sys
import warnings

import numpy as np
from pycalphad import calculate, equilibrium, variables as v

warnings.filterwarnings("ignore")
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import calphad_screen as cs  # noqa: E402

CORE = ["B2_BCC", "HCP_A3", "AL3M5_D88", "SIGMA_D8B", "C14_LAVES", "C15_LAVES", "LIQUID"]
PDENS = (50, 80, 100, 150, 200, 300, 500, 1000)
EXTRA = (60, 120, 250, 400, 700, 2000)
TOL = -200.      # J per mole of atoms; negative on purpose: the sampled driving force is too small, and a phase that is only nearly stable on the sample may be stable


def _solve(db, comps, phases, cond, pd):
    r = equilibrium(db, comps, phases, cond, calc_opts={"pdens": pd})
    g = float(r.GM.values.squeeze())
    return (g if np.isfinite(g) else np.inf), r


def driving(db, comps, p, T, mu, rounds=9, n_new=120, keep=4):
    """largest driving force (J/mol of atoms) of phase p against the chemical potentials mu: coarse sample, then random steps of shrinking size (in the logarithm of the site fractions) from the best points"""
    rng = np.random.default_rng(1)
    size = [len({q.name for q in c} & set(comps)) for c in db.phases[p].constituents]
    cut = np.cumsum(size)[:-1]
    kw = dict(T=float(T), P=101325, N=1, output="GM")

    def value(c):
        n = [str(q) for q in c.component.values]
        d = c.X.values.reshape(-1, len(n)) @ np.array([mu.get(q, 0.) for q in n]) - c.GM.values.ravel()
        return np.where(np.isfinite(d), d, -np.inf), c.Y.values.reshape(len(d), -1)[:, :sum(size)]

    d, y = value(calculate(db, comps, p, pdens=400, **kw))
    if max(size) == 1 or d.max() < -5000:                            # far away: the sample misses at most about 1000 J/mol
        return d.max()
    i = np.argsort(-d)[:keep]
    d, y = d[i], y[i]
    for k in range(rounds):
        z = np.repeat(np.clip(y, 1e-5, 1), n_new, axis=0)
        z = z * np.exp(rng.normal(0, 1.5 * .6**k, z.shape))
        z = np.column_stack([a / a.sum(1, keepdims=True) for a in np.split(z, cut, axis=1)])
        d2, y2 = value(calculate(db, comps, p, points=z, **kw))
        d, y = np.r_[d, d2], np.r_[y, y2]
        i = np.argsort(-d)[:keep]
        d, y = d[i], y[i]
    return d[0]


def robust_eq(db, x, T, bcc="B2_BCC", pdens=None):
    """x: {element: amount}. Returns ([(phase, mole fraction, {element: at.%}, order)], info). pdens is not used any more."""
    s = sum(x.values())
    x = {e: q / s for e, q in sorted(x.items()) if q > 0}
    skip = {"A2_BCC", "BCC_A2", "B2_BCC"} - {bcc}
    if cs._W.get("db") is not db or cs._W.get("skip") != skip or len(cs._W["systems"]) > 1:
        cs._W.update(db=db, systems={}, skip=skip, search=True)
    cs._use_system(x)
    T, seeds = float(T), {}
    g, phs = cs._scan(x, np.array([T]), seeds, check=[T])[0]
    if not phs:
        return [], dict(G=None)
    cond = {**{v.X(e.upper()): x[e] for e in cs._W["els"][:-1]}, v.T: T, v.P: 101325, v.N: 1}
    pts = cs._points(phs)                                                     # chemical potentials: once more with the stable phases only
    r = equilibrium(db, cs._W["comps"], list(pts), cond, model=cs._W["models"], phase_records=cs._W["prf"], calc_opts={"points": {p: np.array(y) for p, y in pts.items()}})
    mu = dict(zip([str(q) for q in r.component.values], r.MU.values.squeeze()))
    worst = max(float(d) for ph in cs._W["phases"] for d, _ in cs._driving(ph, T, mu, seeds))      # J/mol of atoms; not above 0 at the global minimum
    out = [(p, f, {e: round(100 * float(q), 2) for e, q in zip(cs._W["els"], c)}, round(cs.b2_order(p, y), 3)) for p, f, c, y in phs]
    return out, dict(G=round(g, 1), mu=mu, runs=1, at_minimum=1, worst=round(worst, 2), added=[])


def robust_eq_first(db, x, T, bcc="B2_BCC", pdens=PDENS):
    """x: {element: amount}. Returns ([(phase, mole fraction, {element: at.%}, order)], info)"""
    x = {e: q for e, q in x.items() if q > 0}
    s = sum(x.values())
    comps = sorted(e.upper() for e in x) + ["VA"]
    allp = [p for p in db.phases if p not in {"A2_BCC", "BCC_A2", "B2_BCC"} - {bcc} and all({q.name for q in c} & set(comps) for c in db.phases[p].constituents)]
    dep = max(x, key=x.get)
    cond = {**{v.X(e.upper()): q / s for e, q in x.items() if e != dep}, v.T: float(T), v.P: 101325, v.N: 1}
    core = [p for p in dict.fromkeys([bcc] + CORE) if p in allp]
    n0 = len(core)
    runs = []
    for _ in range(4):
        runs += [_solve(db, comps, core, cond, pd) for pd in pdens]
        g, r = min(runs, key=lambda q: q[0])
        if not np.isfinite(g):
            return [], dict(G=None)
        mu = dict(zip([str(q) for q in r.component.values], r.MU.values.squeeze()))
        new = []
        for p in allp:
            if p in core:
                continue
            if driving(db, comps, p, T, mu) > TOL:
                new.append(p)
        if new:
            core += new
            pdens = (100, 200, 500)
        elif sum(q[0] < g + 2 for q in runs) < 3 and pdens != EXTRA:      # few runs agree: search on
            pdens = EXTRA
        else:
            break
    P, N, X, Y = (np.atleast_1d(a.values.squeeze()) for a in (r.Phase, r.NP, r.X, r.Y))
    names = [str(q) for q in r.component.values]
    out = []
    for k, p in enumerate(P):
        if p and N[k] > 1e-4:
            c = len(comps) - 1
            o = float(max(abs(Y[k][:c] - Y[k][c:2 * c]))) if p == "B2_BCC" else 0.
            out.append((str(p), float(N[k]), {e: round(100 * float(X[k][names.index(e.upper())]), 2) for e in x}, round(o, 3)))
    gs = sorted(q[0] for q in runs)
    return out, dict(G=round(g, 1), runs=len(runs), mu=mu, at_minimum=sum(q < g + 2 for q in gs), worst=round(max(q for q in gs if np.isfinite(q)) - g, 1), added=core[n0:])
