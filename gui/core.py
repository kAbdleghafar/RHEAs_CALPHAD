"""
Calculations behind the RHEA9 app (no interface code). Uses the engine of ../calphad_screen.py.

    from core import Settings, parse_alloy, calculate
    x = parse_alloy("HfNbTaTiZr")          # mole fractions
    r = calculate(x, T_K=1473.0)           # dict: rec, phases (table), at_T (table), T0_K, cast, notes

`calculate` is run in a separate process by the app, because the engine keeps its state in module variables.
"""
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path[:0] = [ROOT]
import calphad_screen as cs  # noqa: E402

TDB = os.path.join(ROOT, "database", "RHEA9-SGTE.tdb")
ELEMENTS = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
MASS = dict(Cr=51.9961, Hf=178.49, Mo=95.95, Nb=92.90637, Ta=180.94788, Ti=47.867, V=50.9415, W=183.84, Zr=91.224)
NAMES = {"LIQUID": "Liquid", "BCC_A2": "bcc", "HCP_A3": "hcp", "FCC_A1": "fcc", "C14_LAVES": "Laves C14", "C15_LAVES": "Laves C15",
         "C36_LAVES": "Laves C36", "OMEGA": "omega"}
WINDOW_K, T0_LIMIT_K = 100.0, 600.0     # the two as-cast rules of the paper
# step of the temperature grid, tolerance of the boundaries (K), passes, rechecks
MODES = {"full": (50.0, 5.0, 6, 3), "quick": (100.0, 10.0, 3, 1)}


class AlloyError(ValueError):
    """The composition cannot be used; the message is meant for the user."""


def parse_alloy(text, unit="at"):
    """'HfNbTaTiZr', 'Ti20 V19 Cr61' or 'Mo0.5NbTa' -> mole fractions. An element without a number counts as 1."""
    t = re.sub(r"[\s,;:=_%\-–()]+", " ", text.strip())
    if not t:
        raise AlloyError("Enter an alloy, for example HfNbTaTiZr or Ti20V20Cr20Nb40.")
    parts = re.findall(r"([A-Z][a-z]?) ?(\d*\.?\d+)?", t)
    rest = re.sub(r"([A-Z][a-z]?) ?(\d*\.?\d+)?", "", t).strip()
    if rest or not parts:
        raise AlloyError(f"Could not read “{text}”. Write element symbols followed by amounts, for example Ti20V20Cr20Nb40.")
    x = {}
    for e, n in parts:
        if e in x:
            raise AlloyError(f"{e} appears twice.")
        x[e] = float(n) if n else 1.0
    return normalise(x, unit)


def normalise(x, unit="at"):
    x = {e: float(v) for e, v in x.items() if v}
    out = [e for e in x if e not in ELEMENTS]
    if out:
        raise AlloyError(f"Not in the database: {', '.join(out)}. It covers {', '.join(ELEMENTS)}.")
    if any(v < 0 for v in x.values()) or not x:
        raise AlloyError("Amounts must be positive.")
    if unit == "wt":
        x = {e: v / MASS[e] for e, v in x.items()}
    s = sum(x.values())
    x = {e: v / s for e, v in sorted(x.items()) if v / s >= cs.X_FLOOR}
    if len(x) < 2:
        raise AlloyError("Enter at least two elements.")
    s = sum(x.values())
    return {e: v / s for e, v in x.items()}


def label(x, digits=1):
    return " ".join(f"{e}{round(100 * v, digits):g}" for e, v in x.items())


def t0_bcc_hcp(x, T_max):
    """Highest temperature (K) below T_max at which hcp has a lower Gibbs energy than bcc of the same composition; 300 if none."""
    from pycalphad import calculate as calc
    els = sorted(x, key=str.upper)
    T = np.arange(300.0, 2501.0, 5.0)
    pts = np.array([[x[e] for e in els] + [1.0]])
    g = [calc(cs._W["db"], [e.upper() for e in els] + ["VA"], p, T=T, P=101325, N=1, points=pts, output="GM").GM.values.squeeze()
         for p in ("HCP_A3", "BCC_A2")]
    b = T[(g[0] < g[1]) & (T < T_max)]
    return float(b.max()) if len(b) else 300.0


def _rows(T, phs, els):
    """One row per phase; several bcc phases are numbered by their amount."""
    seen, out = {}, []
    for n, f, c, _ in sorted(phs, key=lambda p: (p[0], -p[1])):
        seen[n] = seen.get(n, 0) + 1
        name = NAMES.get(n, n) + (f" ({seen[n]})" if seen[n] > 1 else "")
        out.append({"T_K": round(float(T), 1), "phase": name, "mole_fraction": round(f, 4), **{e: round(100 * float(v), 2) for e, v in zip(els, c)}})
    return out


def calculate(x, T_K=None, mode="full", tdb=TDB):
    if "db" not in cs._W or cs._W.get("tdb") != tdb:
        cs._init(tdb)
        cs._W["tdb"] = tdb
    step, cs.TOL_K, passes, rechecks = MODES[mode]
    cs.REPORT_T = [] if T_K is None else [float(T_K)]
    cs._use_system(x)
    tmax = cs.T_MAX_W if x.get("W", 0) > 0 else cs.T_MAX
    grid = np.unique(np.concatenate([np.arange(cs.T_MIN, tmax + 1, step), cs.REPORT_T]))
    seeds = {}
    best = cs._robust(x, grid, seeds, max_passes=passes)
    for _ in range(rechecks):                      # as in calphad_screen.screen_alloy
        rec = cs._analyse(0, x, grid, [p for _, p in best], seeds)
        new = cs._robust(x, grid, seeds, max_passes=2)
        changed = False
        for i, (a, b) in enumerate(zip(best, new)):
            if b[0] < a[0] - cs.GM_TOL:
                changed = changed or cs._label(a[1]) != cs._label(b[1])
                best[i] = b
        if not changed:
            break
    else:
        rec = cs._analyse(0, x, grid, [p for _, p in best], seeds)
    if rec.get("status") != "ok":
        raise AlloyError("No melting range was found between 700 K and the highest temperature of the calculation.")
    extra = []                                     # points beside the boundaries, so that the curves meet them
    for k in ("T_solvus_K", "T_solidus_K", "T_liquidus_K"):
        extra += [rec[k] - cs.TOL_K, rec[k] + cs.TOL_K]
    extra = sorted({round(t, 1) for t in extra if t > cs.T_MIN} - set(grid))
    table = list(zip(grid, [p for _, p in best])) + list(zip(extra, [p for _, p in cs._robust(x, extra, seeds, max_passes=2)]))
    table.sort(key=lambda r: r[0])
    els = cs._W["els"]
    phases = pd.DataFrame([q for T, p in table for q in _rows(T, p, els)])
    top = rec["T_liquidus_K"] + 100
    phases = phases[phases.T_K <= top].reset_index(drop=True)
    at_T = None
    if T_K is not None:
        at_T = pd.DataFrame(_rows(T_K, best[int(np.argmin(np.abs(grid - T_K)))][1], els))
    t0 = t0_bcc_hcp(x, rec["T_solidus_K"])
    rec = {k: rec[k] for k in ("T_liquidus_K", "T_solidus_K", "freezing_range_K", "T_solvus_K", "bcc_window_K", "first_second_phase")}
    rec["first_second_phase"] = " + ".join("second bcc" if p == "BCC_A2#2" else NAMES.get(p, p) for p in rec["first_second_phase"].split("+"))
    return dict(x=x, rec=rec, phases=phases, at_T=at_T, T_K=T_K, T0_K=t0, cast=cast_forecast(rec, t0), notes=notes(x, rec, T_K), mode=mode)


def cast_forecast(rec, t0):
    """The two rules of the paper: (single bcc expected?, reason)."""
    near = " This is close to the limit, so the forecast is uncertain." if 50 <= rec["bcc_window_K"] <= 150 else ""
    if rec["bcc_window_K"] < WINDOW_K:
        return False, f"the single-bcc range below the solidus is only {rec['bcc_window_K']:.0f} K wide (limit {WINDOW_K:.0f} K).{near}"
    if t0 > T0_LIMIT_K:
        return False, f"bcc can transform to hcp (martensite) on cooling: T0 = {t0:.0f} K (limit {T0_LIMIT_K:.0f} K)."
    return True, f"the single-bcc range below the solidus is {rec['bcc_window_K']:.0f} K wide (limit {WINDOW_K:.0f} K) and no martensite is expected.{near}"


def notes(x, rec, T_K=None):
    """What the tests of the paper say about the reliability for this alloy."""
    h, out = set(x), []
    if T_K is not None and abs(T_K - rec["T_solvus_K"]) <= 100:
        out.append("The chosen temperature is within 100 K of the calculated solvus. The number of phases is uncertain here.")
    vw = ("V" in h and h & {"Hf", "Zr", "Ta"}) or ("W" in h and h & {"Hf", "Zr"}) or ("Cr" in h and h & {"V", "W"} and h & {"Nb", "Ta"})
    if vw and len(h) > 2 and h != {"Cr", "Nb", "V"}:
        out.append("Laves phases that contain V or W are often calculated as not stable enough. A Laves phase may be missing.")
    if {"Hf", "Zr", "Ti"} & h and sum(x.get(e, 0) for e in ("Hf", "Zr", "Ti")) > 0.4:
        out.append("Oxygen and nitrogen stabilise hcp in alloys rich in Ti, Zr and Hf. They are not in the database.")
    if x.get("Nb", 0) > 0.15 and {"Ti", "Zr"} & h:
        out.append("In Nb–Ti–Zr alloys with more than 15 at.% Nb the calculated solidus was 50 to 150 K below the measured one.")
    if len(h) > 2:
        out.append("Take solidus and solvus as uncertain by about 60 to 100 K. Only one liquidus temperature could be tested.")
    out.append("This is equilibrium. Below about 1100 K the phases may not form in practical times.")
    return out


def binary_diagram(a, b, tdb=TDB):
    """Phase boundaries of a binary: lower convex hull of the Gibbs energies of all phases, every 10 K.
    Table with T_K, phase, x (at.% of b); each two-phase field gives one row for each of its two phases."""
    from pycalphad import Database, calculate as calc
    from scipy.spatial import ConvexHull
    db = Database(tdb)
    comps = sorted([a.upper(), b.upper()]) + ["VA"]
    lo, hi = comps[:2]
    top = cs.T_MAX_W if "W" in comps else cs.T_MAX
    T = np.arange(500.0, top + 1, 10.0)
    X = np.linspace(1e-5, 1 - 1e-5, 801)
    s = np.r_[1e-6, 1e-4, 1e-3, np.arange(0.004, 0.1, 0.004), np.arange(0.1, 0.9, 0.02), np.arange(0.9, 0.998, 0.004), 1 - 1e-3, 1 - 1e-4, 1 - 1e-6]
    x_all, g_all, who = [], [], []
    for ph, d in db.phases.items():
        subs = [sorted({str(z.name) for z in sub} & set(comps)) for sub in d.constituents]
        if not all(subs):
            continue
        if sum({lo, hi} <= set(z) for z in subs) == 1:
            pts = np.column_stack([1 - X, X] + [np.ones_like(X)] * (len(subs) - 1))
        elif len(subs) == 2 and subs[0] == subs[1] == [lo, hi]:
            u, w = (q.ravel() for q in np.meshgrid(s, s))
            pts = np.column_stack([1 - u, u, 1 - w, w])
        else:
            continue
        r = calc(db, comps, ph, T=T, P=101325, N=1, points=pts, output="GM")
        x_all.append(r.X.sel(component=hi).values.reshape(len(T), -1)[0])
        g_all.append(r.GM.values.reshape(len(T), -1))
        who += [ph] * pts.shape[0]
    x, g, who = np.concatenate(x_all), np.concatenate(g_all, axis=1), np.array(who)
    rows = []
    for k, t in enumerate(T):
        y = g[k] - np.interp(x, [0, 1], [g[k][x < 2e-5].min(), g[k][x > 1 - 2e-5].min()])
        low = y <= 1.0                                     # J/mol: points above the line between the elements cannot matter
        i = np.flatnonzero(low)
        v = ConvexHull(np.column_stack([np.r_[x[i], 0.5], np.r_[y[i], 1e6]])).vertices
        v = i[v[v < len(i)]]
        v = v[np.argsort(x[v])]
        for m, n in zip(v[:-1], v[1:]):
            if who[m] != who[n] and x[n] - x[m] > 1e-4 or x[n] - x[m] > 0.03:
                rows += [(t, NAMES.get(who[m], who[m]), round(100 * x[m], 2)), (t, NAMES.get(who[n], who[n]), round(100 * x[n], 2))]
    d = pd.DataFrame(rows, columns=["T_K", "phase", "x"])
    if a.upper() == hi:
        d["x"] = 100 - d.x
    return d


# Table 11 of the paper, shortened
RELIABILITY = [
    ("Is the alloy single bcc at a given temperature?", "good", "82 of 92 heat-treated states right"),
    ("At which temperature does the single-bcc range end?", "fair", "inside the measured limits for 9 of 12 alloys; the others are off by up to 109 K"),
    ("Which second phase forms?", "poor", "right in 18 of 41 multiphase states; Laves phases with V or W are often missed"),
    ("When does the alloy begin to melt?", "fair", "58 K too low on average in Nb–Ti–Zr, up to 150 K in Nb-rich alloys"),
    ("When is it fully molten?", "hardly tested", "one reliable measurement, 162 K below the calculated value"),
    ("Is a cast alloy single bcc?", "fair", "57 of 62 alloys, but 13 of 22 newer ones"),
]
