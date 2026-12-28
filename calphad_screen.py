"""
CALPHAD phase-stability screening of refractory alloys with an open database
(RHEA6-SGTE: Ti-Zr-Nb-Mo-Ta-Hf; RHEA9-SGTE: + Cr, V, W; RHEA10-SGTE: + Al)
using pycalphad.

For every alloy it computes, from equilibrium calculations:
  T_liquidus_K, T_solidus_K, freezing_range_K
  T_solvus_K        lower end of the single-phase BCC window that lies directly
                    below the solidus (= T_solidus if there is no such window)
  bcc_window_K      T_solidus - T_solvus: temperature span in which the alloy
                    can be homogenised as one disordered BCC phase
  first_second_phase  the phase(s) that appear on cooling below T_solvus
  phases_<T>K, bcc_frac_<T>K, single_bcc_<T>K  at the report temperatures
Boundaries are located on a coarse grid and refined by bisection to TOL_K.

Alloys with Al (RHEA10-SGTE only): bcc is the phase B2_BCC, which can be
disordered or ordered (B2). One such phase alone counts as single BCC, ordered
or not, as in the tests of build/al. Phases missed by the sampling are searched
with _add_missing. These results are much less reliable than those without Al.

Input: a CSV/XLSX with one column per element (symbols as headers, at.% or
mole fractions; each row is normalised). The elements of the database are
used; rows containing any other element are skipped. Each alloy is calculated
in its own element system (elements with zero content are left out).

Usage:
    python calphad_screen.py data/pareto_updated.xlsx results/calphad_screening.csv \
        [--tdb database/RHEA9-SGTE.tdb] [--workers 4] [--limit N]
"""
import argparse
import os
import sys
import time
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

ALL_ELEMENTS = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni "
                "Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I "
                "Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt "
                "Au Hg Tl Pb Bi").split()
REPORT_T = [1073.0, 1273.0, 1473.0]           # 800, 1000, 1200 C
T_MIN, T_STEP = 700.0, 50.0
T_MAX = 3400.0         # Ta melts at 3290 K
T_MAX_W = 3800.0       # alloys containing W (W melts at 3695 K)
TOL_K = 5.0
MAX_PASSES = 6         # seeded re-calculation passes (see _robust)
MAX_RECHECKS = 3       # full-grid rechecks after the boundaries are located
GM_TOL = 1e-3          # J/mol: smaller Gibbs-energy improvements are ignored
PDENS = 500            # base sampling density per phase (see _robust for gap detection)
CHUNK = 4              # temperatures per equilibrium call (memory)
MIN_FRAC = 1e-3        # phases below this molar fraction are ignored
SAME_PHASE_DX = 0.01   # two BCC vertices closer than this (max |dx|) are one phase
X_FLOOR = 1e-6         # contents below this are treated as absent
PDENS_AL = 60          # sampling density with Al (about 50 phases); _add_missing refines it
CHUNK_AL = 2
BCC = ("BCC_A2", "B2_BCC", "BCC_B2")
B2_ORDER = 0.05        # difference of the two site fractions from which bcc is called B2
# phases that can exist without Al; every other phase of RHEA10 is a compound of Al
NO_AL_NEEDED = {"LIQUID", "FCC_A1", "HCP_A3", "A2_BCC", "C14_LAVES", "C15_LAVES", "C36_LAVES", "OMEGA", "OMEGA_C32", *BCC}
AL_MIN = 0.05          # the Al compound with the least Al, AlMo4Zr9, has 1/14

_W = {}


def db_elements(tdb):
    from pycalphad import Database
    els = {str(e) for e in Database(tdb).elements} - {"VA", "/-"}
    return [e.capitalize() for e in sorted(els)]


def _init(tdb, pdens=None):
    global PDENS
    if pdens:
        PDENS = int(pdens)
    from pycalphad import Database
    _W.update(db=Database(tdb), systems={})


def _use_system(x):
    """Build (once per worker) and select the models of the alloy's element system."""
    key = tuple(sorted(x))
    S = _W["systems"].get(key)
    if S is None:
        S = _build_system(key)
        _W["systems"][key] = S
    _W.update(S)


def _build_system(els):
    from pycalphad import calculate, variables as v
    from pycalphad.codegen.phase_record_factory import PhaseRecordFactory
    from pycalphad.core.utils import instantiate_models
    db = _W["db"]
    comps = [e.upper() for e in els] + ["VA"]
    # with Al the bcc phase is B2_BCC, whose disordered part is A2_BCC; without Al it is BCC_A2
    al = "AL" in comps
    skip = _W.get("skip") or ({"A2_BCC", "BCC_A2"} if al and "B2_BCC" in db.phases else {"A2_BCC", "B2_BCC"})
    phases = sorted(p for p, ph in db.phases.items()
                    if p not in skip and all(any(s.name in comps for s in sub) for sub in ph.constituents))
    models = instantiate_models(db, comps, phases)
    prf = PhaseRecordFactory(db, comps, {v.N, v.P, v.T}, models)
    # base sampling of every phase's internal degrees of freedom, drawn once
    base = {}
    pdens = PDENS_AL if al else PDENS
    for ph in phases:
        r = calculate(db, comps, ph, T=1000, P=101325, N=1, pdens=pdens, model=models,
                      phase_records=prf, output="GM")
        y = r.Y.values.reshape(-1, r.Y.shape[-1])[:, :len(models[ph].site_fractions)]
        base[ph] = y[np.all(np.isfinite(y), axis=1)]
    return dict(comps=comps, phases=phases, models=models, prf=prf, base=base, els=list(els), al=al)


def _equilibria(x, temps, seeds=None, only=None):
    """Return a list of phase assemblages [[name, fraction, composition, Y, GM], ...] per T.

    seeds: dict phase -> list of site-fraction vectors added to the base sample,
    so that a phase composition found at one temperature is also tried at others.
    only: start from these points alone (same form as seeds). Two compositions of
    one phase can be lost among the many points of the base sample.
    """
    from pycalphad import equilibrium, variables as v
    temps = np.atleast_1d(np.asarray(temps, dtype=float))
    dep = _W["els"][-1].upper()
    conds = {v.P: 101325, v.N: 1}
    for e in _W["els"]:
        if e.upper() != dep:
            conds[v.X(e.upper())] = float(x[e])
    points = {}
    if only:
        points = {ph: np.array(y) for ph, y in only.items()}
    else:
        for ph, y in _W["base"].items():
            extra = (seeds or {}).get(ph)
            points[ph] = np.vstack([y] + ([np.array(extra)] if extra else []))
    out = []
    n_chunk = CHUNK_AL if _W["al"] else CHUNK
    for chunk in np.array_split(temps, int(np.ceil(len(temps) / n_chunk))):
        conds[v.T] = chunk
        eq = equilibrium(_W["db"], _W["comps"], list(points), conds, model=_W["models"],
                         phase_records=_W["prf"], calc_opts={"points": points})
        n = len(chunk)
        P = eq.Phase.values.reshape(n, -1)
        F = eq.NP.values.reshape(n, -1)
        X = eq.X.values.reshape(n, P.shape[1], -1)
        Y = eq.Y.values.reshape(n, P.shape[1], -1)
        G = eq.GM.values.reshape(n)
        for i in range(n):
            out.append((float(G[i]), _assemblage(P[i], F[i], X[i], Y[i])))
    return out


def _collect(seeds, results):
    for _, phs in results:
        for name, _, _, y in phs:
            nsf = len(_W["models"][name].site_fractions)
            yy = list(np.round(y[:nsf], 6))
            lst = seeds.setdefault(name, [])
            if not any(np.max(np.abs(np.array(yy) - np.array(o))) < 1e-4 for o in lst):
                lst.append(yy)
    return seeds


def _robust(x, temps, seeds, max_passes=MAX_PASSES):
    """Repeat the calculation, each time adding every phase composition found
    so far (at any temperature) as a starting point, and keep the lowest Gibbs
    energy at each temperature, until no temperature improves. A miscibility
    gap found at one temperature is thereby carried to its neighbours."""
    best = _equilibria(x, temps, seeds)
    _collect(seeds, best)
    for _ in range(max_passes - 1):
        new = _equilibria(x, temps, seeds)
        _collect(seeds, new)
        improved = [b[0] < a[0] - GM_TOL for a, b in zip(best, new)]
        best = [b if imp else a for a, b, imp in zip(best, new, improved)]
        if not any(improved):
            break
    return best


def _driving(ph, T, mu, seeds, rounds=12, n_new=60, starts=6, polish=40):
    """Driving forces (J/mol of atoms) of a phase against the chemical potentials mu at its local maxima, and
    their site fractions: the sample, random steps of shrinking size from several distinct good points, then steps
    along the gradient."""
    from pycalphad import calculate
    sizes = [len(c) for c in _W["models"][ph].constituents]
    cut = np.cumsum(sizes)[:-1]

    def value(y):
        c = calculate(_W["db"], _W["comps"], ph, points=y, T=float(T), P=101325, N=1, output="GM",
                      model=_W["models"], phase_records=_W["prf"])
        names = [str(q) for q in c.component.values]
        d = c.X.values.reshape(-1, len(names)) @ np.array([mu.get(q, 0.0) for q in names]) - c.GM.values.ravel()
        return np.where(np.isfinite(d), d, -np.inf)

    y = np.vstack([_W["base"][ph]] + ([np.array(seeds[ph])] if seeds.get(ph) else []))
    d = value(y)
    i = int(np.argmax(d))
    if max(sizes) == 1 or d[i] < -8000:          # nothing to refine, or too far away
        return [(d[i], y[i])]
    # the best point, then the best one that differs from all chosen ones by more than 0.15 in a site fraction, and so on
    best, free, dd = [], np.isfinite(d), d.copy()
    while len(best) < starts and free.any():
        dd[~free] = -np.inf
        i = int(np.argmax(dd))
        best.append(i)
        free &= np.max(np.abs(y - y[i]), axis=1) > 0.15
    d, y = d[best], y[best]
    rng = np.random.default_rng(1)
    for k in range(rounds):
        z = np.repeat(np.clip(y, 1e-5, 1), n_new, axis=0)
        z = z * np.exp(rng.normal(0, 1.5 * 0.75**k, z.shape))
        z = np.column_stack([a / a.sum(1, keepdims=True) for a in np.split(z, cut, axis=1)])
        e = value(z).reshape(len(y), n_new)
        m = np.argmax(e, axis=1)
        for q in np.flatnonzero(e[np.arange(len(y)), m] > d):
            d[q], y[q] = e[q, m[q]], z[q * n_new + m[q]]
    # y -> y exp(step * gradient / RT): the exact solution for ideal mixing, so few steps are enough
    n, h, steps = y.shape[1], 1e-3, np.array([4, 2, 1, 0.5, 0.25, 0.1, 0.03, 0.01])
    norm = lambda z: np.column_stack([a / a.sum(1, keepdims=True) for a in np.split(z, cut, axis=1)])
    y = norm(np.clip(y, 1e-8, 1))
    d = np.where(np.isfinite(e := value(y)), e, d)
    for k in range(polish):
        up = value(norm((y[:, None, :] * (1 + h * np.eye(n))).reshape(-1, n))).reshape(len(y), n)
        dn = value(norm((y[:, None, :] * (1 - h * np.eye(n))).reshape(-1, n))).reshape(len(y), n)
        g = np.nan_to_num((up - dn) / (2 * h * y), nan=0, posinf=0, neginf=0) / (8.314 * T)
        z = norm(np.clip(y[:, None, :] * np.exp(np.clip(steps[None, :, None] * g[:, None, :], -5, 5)), 1e-12, None).reshape(-1, n))
        e = value(z).reshape(len(y), len(steps))
        m = np.argmax(e, axis=1)
        gain = e[np.arange(len(y)), m] - d
        for q in np.flatnonzero(gain > 0):
            d[q], y[q] = e[q, m[q]], z[q * len(steps) + m[q]]
        if gain.max() < 0.01:
            break
    return list(zip(d, y))


def _add_missing(x, temps, best, seeds, tol=0.1):
    """Alloys with Al: test every phase, also the stable ones, against the chemical potentials of the equilibria
    found, and add the compositions that would lower the energy to the seeds. Returns for every temperature the
    points for new starts (_starts; None if nothing was found)."""
    from pycalphad import equilibrium, variables as v
    out = []
    for T, (g, phs) in zip(temps, best):
        out.append(None)
        if not phs:
            continue
        new = False
        stable = sorted({p[0] for p in phs})
        conds = {v.P: 101325, v.N: 1, v.T: float(T)}
        conds.update({v.X(e.upper()): float(x[e]) for e in _W["els"][:-1]})
        points = {p: np.vstack([_W["base"][p]] + ([np.array(seeds[p])] if seeds.get(p) else [])) for p in stable}
        eq = equilibrium(_W["db"], _W["comps"], stable, conds, model=_W["models"], phase_records=_W["prf"], calc_opts={"points": points})
        mu = dict(zip([str(q) for q in eq.component.values], eq.MU.values.squeeze()))
        if not all(np.isfinite(q) for q in mu.values()):
            continue
        if float(eq.GM.values.squeeze()) < g - GM_TOL:       # this solution is better than the one given
            phs = _assemblage(*(a.values.squeeze() for a in (eq.Phase, eq.NP, eq.X, eq.Y)))
            _collect(seeds, [(0, phs)])
            new = True
        found = {}
        for ph in _W["phases"]:
            for d, y in _driving(ph, T, mu, seeds):
                if d > tol:
                    found.setdefault(ph, []).append(list(np.round(y, 6)))
        for ph, y in found.items():
            seeds.setdefault(ph, []).extend(y)
        if found or new:
            out[-1] = _starts(phs, found)
    return out


def _starts(phs, found):
    """Two sets of starting points: the stable phases and the compositions found; the same, and the stable phases
    shifted away from the compositions found and in random directions. A phase that has exactly the composition of
    the alloy must move before a second phase can balance it."""
    known, rng, lean, wide = _points(phs), np.random.default_rng(1), {}, {}
    comp = {}                                                # overall composition of each point found
    for ph, ys in found.items():
        for y in ys:
            if not any(np.max(np.abs(np.array(y) - np.array(o))) < 0.01 for o in lean.get(ph, [])):
                lean.setdefault(ph, []).append(y)
                comp.setdefault(ph, []).append(_composition(ph, y))
    others = [c for cs_ in comp.values() for c in cs_]
    for ph, ys in known.items():
        names = [str(q.species.name) for q in _W["models"][ph].site_fractions]
        cut = np.cumsum([len(c) for c in _W["models"][ph].constituents])[:-1]
        norm = lambda z: np.column_stack([a / a.sum(1, keepdims=True) for a in np.split(z, cut, axis=1)])
        for y in ys:
            z = [np.array(y) * np.exp(rng.normal(0, w, (30, len(y)))) for w in (0.01, 0.05, 0.2)]
            c = _composition(ph, y)
            for o in others:
                for t in (0.01, 0.03, 0.1, 0.3):
                    k = {e: max(1 - t * (o.get(e, 0) - q) / q, 0.05) if q > 1e-9 else 1 for e, q in c.items()}
                    z.append(np.array([[a * k.get(n, 1) for a, n in zip(y, names)]]))
            wide.setdefault(ph, []).extend(list(q) for q in norm(np.vstack(z)))
    both = {p: known.get(p, []) + lean.get(p, []) for p in {**known, **lean}}
    return [both, {p: both[p] + wide.get(p, []) for p in both}]


def _tangent_points(x, T, points, seeds, rounds=15, tol=0.05):
    """If the solver does not take up a more stable phase: linear programme for the mixture of fixed points with the
    lowest energy; its chemical potentials give new points (_driving), and so on. Returns the points of the mixture."""
    from pycalphad import calculate
    from scipy.optimize import linprog
    els = [e.upper() for e in _W["els"]]
    b = np.array([float(x[e]) for e in _W["els"]])
    pts = []                                                 # (phase, site fractions, composition, energy)

    def add(ph, ys):
        c = calculate(_W["db"], _W["comps"], ph, points=np.array(ys), T=float(T), P=101325, N=1, output="GM",
                      model=_W["models"], phase_records=_W["prf"])
        k = [[str(q) for q in c.component.values].index(e) for e in els]
        for y, a, g in zip(ys, c.X.values.reshape(len(ys), -1)[:, k], c.GM.values.ravel()):
            if np.isfinite(g):
                pts.append((ph, list(y), a, float(g)))

    for ph in points:
        add(ph, list(points[ph]) + [list(q) for q in _W["base"][ph]])
    for _ in range(rounds):
        r = linprog([p[3] for p in pts], A_eq=np.array([p[2] for p in pts]).T, b_eq=b, method="highs")
        if r.status != 0:
            return None
        mu, new = dict(zip(els, r.eqlin.marginals)), 0
        for ph in points:
            ys = [list(y) for d, y in _driving(ph, T, mu, seeds) if d > tol]
            if ys:
                add(ph, ys)
                new += 1
        if not new:
            break
    q = {}
    for p, a in zip(pts, r.x):
        if a > 1e-6:
            q.setdefault(p[0], []).append(p[1])
    return q


def _composition(ph, y):
    """Mole fractions of the elements of a phase with site fractions y."""
    m, n = _W["models"][ph], {}
    for s, q in zip(m.site_fractions, y):
        if s.species.name != "VA":
            n[s.species.name] = n.get(s.species.name, 0) + float(m.site_ratios[s.sublattice_index]) * q
    t = sum(n.values())
    return {e: q / t for e, q in n.items()}


def _points(phs):
    """Site fractions of the phases of an equilibrium, in the form of seeds."""
    p = {}
    for n, _, _, y in phs:
        p.setdefault(n, []).append(list(y[:len(_W["models"][n].site_fractions)]))
    return p


def _scan(x, grid, seeds, max_passes=MAX_PASSES, rounds=6, check=None):
    """_robust over the grid; with Al (or _W["search"]) also a search for phases that the sampling missed, every 200 K."""
    check = REPORT_T if check is None else list(check)
    best = _robust(x, grid, seeds, max_passes)
    if not (_W["al"] or _W.get("search")):
        return best
    def keep(i, new):
        if new[1] and new[0] < best[i][0] - GM_TOL:
            best[i] = new
            _collect(seeds, [new])
            return True
        return False

    for _ in range(rounds):
        k = [i for i, T in enumerate(grid) if (T % 200 == 100 or T in check) and [p[0] for p in best[i][1]] != ["LIQUID"]]
        start = _add_missing(x, [grid[i] for i in k], [best[i] for i in k], seeds)
        if not any(start):
            break
        for i, p in zip(k, start):
            if p and not any([keep(i, _equilibria(x, [grid[i]], only=q)[0]) for q in p]):
                q = _tangent_points(x, grid[i], p[0], seeds)
                if q:
                    keep(i, _equilibria(x, [grid[i]], only=q)[0])
        for i, new in enumerate(_robust(x, grid, seeds, max_passes)):
            keep(i, new)
        # try the phases of the neighbouring temperatures, upwards and downwards
        n = len(grid)
        for i, j in [(i, i - 1) for i in range(1, n)] + [(i, i + 1) for i in range(n - 2, -1, -1)]:
            if best[j][1] and _label(best[i][1]) != _label(best[j][1]):
                keep(i, _equilibria(x, [grid[i]], only=_points(best[j][1]))[0])
    return best


def b2_order(name, y):
    """Difference of the site fractions of the two bcc sublattices; 0 for other phases and disordered bcc."""
    if name not in ("B2_BCC", "BCC_B2"):
        return 0.0
    n = len(_W["els"])
    return float(np.max(np.abs(y[:n] - y[n:2 * n])))


def _assemblage(names, fracs, comps, ys):
    phs = []
    for n, f, c, y in zip(names, fracs, comps, ys):
        if not n or not np.isfinite(f) or f < MIN_FRAC:
            continue
        for p in phs:          # merge duplicate vertices of the same phase
            if p[0] == n and np.nanmax(np.abs(p[2] - c)) < SAME_PHASE_DX:
                p[1] += f
                break
        else:
            phs.append([str(n), float(f), np.array(c, dtype=float), np.array(y, dtype=float)])
    return phs


def _label(phs):
    if not phs:
        return "FAILED"
    counts = {}
    for n, *_ in phs:
        counts[n] = counts.get(n, 0) + 1
    return "+".join(f"{n}#{k}" if k > 1 else n for n, k in sorted(counts.items()))


def _state(phs):
    """'L' all liquid, 'LS' liquid+solid, 'B' single BCC, 'M' multiphase solid, 'X' failed."""
    if not phs:
        return "X"
    names = [p[0] for p in phs]
    if "LIQUID" in names:
        return "L" if len(names) == 1 else "LS"
    if len(names) == 1 and names[0] in BCC:
        return "B"
    return "M"


def _bisect(x, lo, hi, pred, seeds):
    """pred(lo) is False, pred(hi) is True; find the boundary to TOL_K."""
    while hi - lo > TOL_K:
        mid = 0.5 * (lo + hi)
        if pred(_robust(x, [mid], seeds)[0][1]):
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def screen_alloy(args):
    """Scan, locate boundaries, then re-scan the grid with every composition
    found so far (the bisections add new ones) and repeat while any grid state
    changes, so that boundaries and report temperatures agree."""
    idx, x = args
    t0 = time.time()
    _use_system(x)
    tmax = T_MAX_W if x.get("W", 0) > 0 else T_MAX
    grid = np.unique(np.concatenate([np.arange(T_MIN, tmax + 1, T_STEP), REPORT_T]))
    seeds = {}
    best = _scan(x, grid, seeds)
    for attempt in range(MAX_RECHECKS):
        rec = _analyse(idx, x, grid, [phs for _, phs in best], seeds)
        new = _robust(x, grid, seeds, max_passes=2)
        changed = False
        for i, (a, b) in enumerate(zip(best, new)):
            if b[0] < a[0] - GM_TOL:
                changed = changed or _label(a[1]) != _label(b[1])
                best[i] = b
        if not changed:
            break
    else:
        rec = _analyse(idx, x, grid, [phs for _, phs in best], seeds)
        rec["note"] = "phase states still changing after rechecks"
    rec["rechecks"] = attempt + 1
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


def false_al_phases(phs):
    """Al compounds of an equilibrium that hold almost no Al. Some of their endmembers without Al lie only 0 to 300 J/mol
    of atoms above the pure elements in RHEA10, so such a phase is an error of the database (build/al/README.md)."""
    if not _W["al"]:
        return []
    k = _W["els"].index("Al")
    return sorted({p[0] for p in phs if p[0] not in NO_AL_NEEDED and p[2][k] < AL_MIN})


def _analyse(idx, x, grid, res, seeds):
    st = [_state(r) for r in res]
    rec = {"row": idx}

    # liquidus: lowest T on the grid where the alloy is fully liquid (scan down)
    iL = next((i for i in range(len(grid)) if st[i] == "L"), None)
    # solidus: highest T with no liquid
    solid = [i for i in range(len(grid)) if st[i] in ("B", "M")]
    if iL is None or not solid or iL == 0:
        rec["status"] = "no_liquidus_in_range" if iL is None else "no_solid_in_range"
        return rec
    iS = max(i for i in solid if i < iL)
    TL = _bisect(x, grid[iL - 1], grid[iL], lambda p: _state(p) == "L", seeds)
    TS = _bisect(x, grid[iS], grid[iS + 1], lambda p: "LIQUID" in [q[0] for q in p], seeds)
    rec.update(T_liquidus_K=round(TL, 1), T_solidus_K=round(TS, 1),
               freezing_range_K=round(TL - TS, 1))

    # single-BCC window directly below the solidus
    if st[iS] == "B":
        j = iS
        while j - 1 >= 0 and st[j - 1] == "B":
            j -= 1
        if j == 0:
            TV = grid[0]
            rec["first_second_phase"] = "none above %.0f K" % grid[0]
        else:
            TV = _bisect(x, grid[j - 1], grid[j], lambda p: _state(p) == "B", seeds)
            below = _robust(x, [TV - TOL_K], seeds)[0][1]
            rec["first_second_phase"] = "+".join(sorted({p[0] for p in below} - set(BCC))) \
                or "BCC_A2#2"
        rec["T_solvus_K"] = round(TV, 1)
    else:
        rec["T_solvus_K"] = round(TS, 1)
        rec["first_second_phase"] = "+".join(sorted({p[0] for p in res[iS]} - set(BCC))) \
            or "BCC_A2#2"
    rec["bcc_window_K"] = round(rec["T_solidus_K"] - rec["T_solvus_K"], 1)

    for T in REPORT_T:
        i = int(np.argmin(np.abs(grid - T)))
        phs = res[i]
        tag = f"{int(T)}K"
        rec[f"phases_{tag}"] = _label(phs)
        rec[f"bcc_frac_{tag}"] = round(sum(p[1] for p in phs if p[0] in BCC), 4)
        rec[f"single_bcc_{tag}"] = _state(phs) == "B"
        sec = {}
        for p in phs:
            if p[0] not in BCC:
                sec[p[0]] = sec.get(p[0], 0) + p[1]
        rec[f"laves_frac_{tag}"] = round(sum(f for n, f in sec.items() if "LAVES" in n), 4)
        rec[f"hcp_frac_{tag}"] = round(sec.get("HCP_A3", 0), 4)
    if _W["al"]:
        rec["false_al_phase"] = "+".join(sorted({n for phs in res for n in false_al_phases(phs)}))
    # single-BCC grid points below the solvus (re-entrant single phase) are
    # unusual; flag them for inspection rather than hide them
    rec["single_bcc_points_below_solvus"] = int(sum(
        1 for T, s in zip(grid, st) if s == "B" and T < rec["T_solvus_K"] - TOL_K))
    rec["status"] = "ok"
    return rec


def load_alloys(path, elements):
    df = pd.read_excel(path) if path.lower().endswith((".xlsx", ".xls")) else pd.read_csv(path)
    df.columns = df.columns.astype(str).str.strip()
    for e in elements:
        if e not in df.columns:
            df[e] = 0.0
    comp = df[elements].apply(pd.to_numeric, errors="coerce").fillna(0.0)
    other = [c for c in df.columns if c in ALL_ELEMENTS and c not in elements]
    outside = (df[other].apply(pd.to_numeric, errors="coerce").fillna(0) > 0).any(axis=1) \
        if other else pd.Series(False, index=df.index)
    tot = comp.sum(axis=1)
    x = comp.div(tot, axis=0)
    jobs = []
    for i in df.index:
        if outside[i] or tot[i] <= 0:
            continue
        xi = {e: float(x.at[i, e]) for e in elements if x.at[i, e] >= X_FLOOR}
        s = sum(xi.values())
        jobs.append((int(i), {e: xi[e] / s for e in xi}))
    return df, jobs, outside


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--tdb", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                  "database", "RHEA6-SGTE.tdb"))
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 0))
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--pdens", type=int, default=PDENS,
                    help="base sampling density per phase (default %(default)s)")
    ap.add_argument("--first", default=None,
                    help="comma-separated boolean columns; rows true in any of them run first")
    a = ap.parse_args()

    elements = db_elements(a.tdb)
    df, jobs, outside = load_alloys(a.input, elements)
    if outside.any():
        print(f"skipping {int(outside.sum())} rows that contain elements outside {'-'.join(elements)}")
    if a.first:
        cols = [c.strip() for c in a.first.split(",")]
        pri = df[cols].fillna(False).astype(bool).any(axis=1)
        jobs.sort(key=lambda j: (not pri.at[j[0]], j[0]))
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    partial = a.output + ".partial.csv"
    done = set()
    recs = []
    if os.path.exists(partial):                      # resume an interrupted run
        prev = pd.read_csv(partial)
        recs = prev.to_dict("records")
        done = set(prev["row"].astype(int))
        jobs = [j for j in jobs if j[0] not in done]
        print(f"resuming: {len(done)} alloys already done")
    if a.limit:
        jobs = jobs[: a.limit]
    if "Al" in elements and any("Al" not in j[1] or not j[1]["Al"] for j in jobs):
        print("note: some alloys have no Al. Use RHEA9-SGTE.tdb for them: below about 880 K, RHEA10-SGTE.tdb gives a "
              "false Al2Ti-type compound in alloys rich in Nb and Ti")
    if "Al" in elements:
        print("note: the column false_al_phase names Al compounds that were calculated with almost no Al. They are errors of the database")
    print(f"{len(jobs)} alloys to run, {a.workers} workers, database {a.tdb}", flush=True)
    t0 = time.time()
    with Pool(a.workers, initializer=_init, initargs=(a.tdb, a.pdens)) as pool:
        for k, r in enumerate(pool.imap_unordered(screen_alloy, jobs, chunksize=1), 1):
            recs.append(r)
            if k % 10 == 0 or k == len(jobs):
                pd.DataFrame(recs).to_csv(partial, index=False)
                el = time.time() - t0
                print(f"  {k}/{len(jobs)}  {el/60:.1f} min elapsed, ~{el/k*(len(jobs)-k)/60:.1f} min left",
                      flush=True)
    res = pd.DataFrame(recs).set_index("row").sort_index()
    out = df.join(res, how="inner")
    out.to_csv(a.output, index=False)
    if os.path.exists(partial):
        os.remove(partial)
    print(f"wrote {a.output} ({len(out)} rows) in {(time.time()-t0)/60:.1f} min")


if __name__ == "__main__":
    sys.exit(main())
