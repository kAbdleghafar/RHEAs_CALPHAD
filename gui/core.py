"""
Calculations behind the app (no interface code). Uses the engine of ../calphad_screen.py.
Alloys without Al are calculated with RHEA9-SGTE, alloys with Al with RHEA10-SGTE.

    from core import parse_alloy, calculate
    x = parse_alloy("HfNbTaTiZr")          # mole fractions
    r = calculate(x, T_K=1473.0)           # dict: rec, phases (table), at_T (table), T0_K, cast, notes, false_al, database

`calculate` is run in a separate process by the app, because the engine keeps the loaded database in module variables.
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
TDB_AL = os.path.join(ROOT, "database", "RHEA10-SGTE.tdb")
ELEMENTS = ["Al", "Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
MASS = dict(Al=26.98154, Cr=51.9961, Hf=178.49, Mo=95.95, Nb=92.90637, Ta=180.94788, Ti=47.867, V=50.9415, W=183.84, Zr=91.224)
MELTING_K = dict(Cr=2180, Hf=2506, Mo=2896, Nb=2750, Ta=3290, Ti=1941, V=2183, W=3695, Zr=2128)
NAMES = {"LIQUID": "Liquid", "BCC_A2": "bcc", "HCP_A3": "hcp", "FCC_A1": "fcc", "C14_LAVES": "Laves C14", "C15_LAVES": "Laves C15",
         "C36_LAVES": "Laves C36", "OMEGA": "omega", "OMEGA_C32": "omega", "B2_BCC": "bcc", "SIGMA_D8B": "sigma", "ALM3_A15": "A15", "ALTI_L10": "gamma-TiAl",
         "ALTI3_D019": "alpha2-Ti3Al", "ALTATI2_O": "O phase", "TAU_L12": "tau L12", "TAU1": "tau1"}
WINDOW_K, T0_LIMIT_K = 100.0, 600.0     # the two as-cast rules of the paper
# step of the temperature grid, tolerance of the boundaries (K), passes, rechecks
MODES = {"full": (50.0, 5.0, 6, 3), "quick": (100.0, 10.0, 3, 1)}


def phase_name(p, y=None):
    """Name for the user. y: site fractions; a B2_BCC phase with two different sublattices is B2, otherwise it is bcc."""
    if y is not None and cs.b2_order(p, y) > cs.B2_ORDER:
        return "B2"
    if p in NAMES:
        return NAMES[p]
    a, _, b = p.partition("_")                       # AL3M5_D88 -> Al3M5 D88
    return " ".join([re.sub("AL|CR|HF|MO|NB|TA|TI|ZR", lambda m: m[0].capitalize(), a), b.lower() if b.isalpha() and len(b) > 2 else b]).strip()


def database(x):
    return TDB_AL if "Al" in x else TDB


# Table S7 of the paper: measured phase sets that are right, of how many
TERNARY_AL = {frozenset(k.split("-")): v for k, v in {"Al-Cr-Nb": (24, 26), "Al-V-Zr": (15, 16), "Al-Nb-Zr": (31, 46), "Al-Mo-Zr": (17, 30), "Al-Nb-Ti": (30, 52),
              "Al-Ta-Ti": (13, 32), "Al-Ti-Zr": (9, 18), "Al-Mo-Ti": (7, 21), "Al-Cr-Ti": (5, 7)}.items()}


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
    for n, f, c, y in sorted(phs, key=lambda p: (p[0], -p[1])):
        n = phase_name(n, y)
        seen[n] = seen.get(n, 0) + 1
        name = n + (f" ({seen[n]})" if seen[n] > 1 else "")
        out.append({"T_K": round(float(T), 1), "phase": name, "mole_fraction": round(f, 4), **{e: round(100 * float(v), 2) for e, v in zip(els, c)}})
    return out


def _has_b2(phs):
    return any(phase_name(p[0], p[3]) == "B2" for p in phs)


def calculate(x, T_K=None, mode="full", tdb=None):
    keep = cs.TOL_K, cs.REPORT_T
    try:
        return _calculate(x, T_K, mode, tdb)
    finally:                                       # the settings of the engine belong to the caller
        cs.TOL_K, cs.REPORT_T = keep


def _calculate(x, T_K, mode, tdb):
    al, tdb = "Al" in x, tdb or database(x)
    if "db" not in cs._W or cs._W.get("tdb") != tdb:
        cs._init(tdb)
        cs._W["tdb"] = tdb
    if al:
        cs._W["systems"].clear()                   # about 50 phases per system: keep only the current one in memory
    step, cs.TOL_K, passes, rechecks = MODES[mode]
    cs.REPORT_T = [] if T_K is None else [float(T_K)]
    cs._use_system(x)
    tmax = cs.T_MAX_W if x.get("W", 0) > 0 else cs.T_MAX
    grid = np.unique(np.concatenate([np.arange(cs.T_MIN, tmax + 1, step), cs.REPORT_T]))
    seeds = {}
    best = cs._scan(x, grid, seeds, max_passes=passes, rounds=6 if mode == "full" else 3)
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
    if al:
        k = [i for i, (_, p) in enumerate(best) if _has_b2(p)]
        rec["T_B2_K"] = None if not k else round(cs._bisect(x, grid[k[-1]], grid[k[-1] + 1], lambda p: not _has_b2(p), seeds), 1)
    extra = []                                     # points beside the boundaries, so that the curves meet them
    for k in ("T_solvus_K", "T_solidus_K", "T_liquidus_K") + (("T_B2_K",) if rec.get("T_B2_K") else ()):
        extra += [rec[k] - cs.TOL_K, rec[k] + cs.TOL_K]
    extra = sorted({round(t, 1) for t in extra if t > cs.T_MIN} - set(grid))
    table = list(zip(grid, [p for _, p in best])) + list(zip(extra, [p for _, p in cs._robust(x, extra, seeds, max_passes=2)]))
    table.sort(key=lambda r: r[0])
    els = cs._W["els"]
    false_al = [(float(T), n) for T, p in table for n in cs.false_al_phases(p)]
    phases = pd.DataFrame([q for T, p in table for q in _rows(T, p, els)])
    top = rec["T_liquidus_K"] + 100
    phases = phases[phases.T_K <= top].reset_index(drop=True)
    at_T = None
    if T_K is not None:
        at_T = pd.DataFrame(_rows(T_K, best[int(np.argmin(np.abs(grid - T_K)))][1], els))
    t0 = None if al else t0_bcc_hcp(x, rec["T_solidus_K"])
    if rec["first_second_phase"] == "BCC_A2#2" and al:       # two bcc-type phases: is one of them B2?
        low = min(table, key=lambda r: abs(r[0] - (rec["T_solvus_K"] - cs.TOL_K)))[1]
        if _has_b2(low):
            rec["first_second_phase"] = "B2"
    rec = {k: rec.get(k) for k in ("T_B2_K", "T_liquidus_K", "T_solidus_K", "freezing_range_K", "T_solvus_K", "bcc_window_K", "first_second_phase")}
    rec["first_second_phase"] = " + ".join("second bcc" if p == "BCC_A2#2" else p if p.startswith("none") else phase_name(p) for p in rec["first_second_phase"].split("+"))
    return dict(x=x, rec=rec, phases=phases, at_T=at_T, T_K=T_K, T0_K=t0, cast=None if al else cast_forecast(rec, t0), notes=false_al_note(false_al) + notes(x, rec, T_K), false_al=sorted({phase_name(n) for _, n in false_al}), mode=mode,
                database=os.path.basename(tdb)[:-4])


def cast_forecast(rec, t0):
    """The two rules of the paper: (single bcc expected?, reason)."""
    near = " This is close to the limit, so the forecast is uncertain." if 50 <= rec["bcc_window_K"] <= 150 else ""
    if rec["bcc_window_K"] < WINDOW_K:
        return False, f"the single-bcc range below the solidus is only {rec['bcc_window_K']:.0f} K wide (limit {WINDOW_K:.0f} K).{near}"
    if t0 > T0_LIMIT_K:
        return False, f"bcc can transform to hcp (martensite) on cooling: T0 = {t0:.0f} K (limit {T0_LIMIT_K:.0f} K)."
    return True, f"the single-bcc range below the solidus is {rec['bcc_window_K']:.0f} K wide (limit {WINDOW_K:.0f} K) and no martensite is expected.{near}"


def false_al_note(found):
    """found: (temperature, phase) of every Al compound calculated with almost no Al."""
    if not found:
        return []
    T = [t for t, _ in found]
    names = " and ".join(sorted({phase_name(n) for _, n in found}))
    return [f"**False phase:** {names} is calculated with almost no Al between {min(T):.0f} and {max(T):.0f} K. This is an error of the database, not a real phase. "
            "Do not use the phases, the solvus or the next phase on cooling in this range."]


def notes(x, rec, T_K=None):
    """What the tests of the paper say about the reliability for this alloy."""
    h, out = set(x), []
    if "Al" in h:
        return notes_al(x, rec, T_K)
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


def notes_al(x, rec, T_K=None):
    """The same for alloys with Al (Section 3.7 of the paper)."""
    h, out = set(x), []
    if frozenset(h) in TERNARY_AL:
        a, b = TERNARY_AL[frozenset(h)]
        out.append(f"For this ternary system {a} of {b} measured phase sets are right. Most of these data were used to build the database, so this is not an independent test.")
    elif len(h) == 3:
        out.append("This ternary system was not tested. Extrapolation from the binaries alone was right for only 57 of 248 phase sets in other ternaries with Al.")
    elif len(h) > 3:
        a, b, c = (48, 69, 49) if "Zr" in h else (31, 39, 20)
        out.append(f"Single phase or not: right for {a} of {b} heat-treated states with{'' if 'Zr' in h else 'out'} Zr; always giving the more frequent answer is right for {c}.")
        out.append("Which phases form: all phases right in only 42 of 93 states. Always answering “one disordered bcc phase” gives 36.")
        if h & {"Hf", "W"}:
            out.append("No heat-treated alloy with Al and Hf or W was in the tests.")
    if len(h) > 2:
        out.append("B2 order: found in only 3 of 22 states that contain it. If no B2 is shown, the alloy may still have it.")
        out.append("Melting temperatures of alloys with Al were not tested.")
    if T_K is not None and abs(T_K - rec["T_solvus_K"]) <= 100 and rec["bcc_window_K"] > 0:
        out.append("The chosen temperature is within 100 K of the calculated solvus. The number of phases is uncertain here.")
    out.append("This is equilibrium. Below about 1100 K the phases may not form in practical times.")
    return out


def _binary_points(subs, X, s, u=None):
    """Site fractions of a phase in a binary (subs: the elements on each sublattice): every mixture of its sublattices, or the given ones (u)."""
    import itertools
    mix = [k for k, z in enumerate(subs) if len(z) == 2]
    if u is None:
        axis = X if len(mix) == 1 else s if len(mix) == 2 else s[::4]
        u = np.array(list(itertools.product(axis, repeat=len(mix)))).reshape(-1, len(mix)) if mix else np.zeros((1, 0))
        if len(mix) == 2 and subs[-1] == ["VA"]:                     # B2: add the disordered states
            u = np.vstack([u, np.column_stack([X, X])])
    cols, k = [], 0
    for z in subs:
        if len(z) == 2:
            cols += [1 - u[:, k], u[:, k]]
            k += 1
        else:
            cols.append(np.ones(len(u)))
    return np.column_stack(cols), u


def _hulls(parts):
    """Lower convex hull at every temperature: lists of (part, point, x) in the order of x."""
    from scipy.spatial import ConvexHull
    x = np.concatenate([p[3] for p in parts])
    part = np.concatenate([np.full(len(p[3]), k) for k, p in enumerate(parts)])
    point = np.concatenate([np.arange(len(p[3])) for p in parts])
    out = []
    for k in range(len(parts[0][4])):
        g = np.concatenate([p[4][k] for p in parts])
        y = g - np.interp(x, [0, 1], [g[x < 2e-5].min(), g[x > 1 - 2e-5].min()])
        i = np.flatnonzero(y <= 1.0)                       # J/mol: points above the line between the elements cannot matter
        v = ConvexHull(np.column_stack([np.r_[x[i], 0.5], np.r_[y[i], 1e6]])).vertices
        v = i[v[v < len(i)]]
        v = v[np.argsort(x[v])]
        out.append([(int(part[m]), int(point[m]), float(x[m])) for m in v])
    return out


def binary_diagram(a, b, tdb=None):
    """Phase boundaries of a binary: lower convex hull of the Gibbs energies of all phases, every 10 K.
    Table with T_K, phase, x (at.% of b); each two-phase field gives one row for each of its two phases."""
    from pycalphad import Database, calculate as calc
    if a == b or not {a, b} <= set(ELEMENTS):
        raise AlloyError(f"A binary diagram needs two different elements of {', '.join(ELEMENTS)}.")
    al = "Al" in (a, b)
    db = Database(tdb or (TDB_AL if al else TDB))
    comps = sorted([a.upper(), b.upper()]) + ["VA"]
    lo, hi = comps[:2]
    top = cs.T_MAX_W if "W" in comps else cs.T_MAX
    if al:                                         # above the melting point of the metal, solids can wrongly return (Al-Mo at 3240 K)
        top = MELTING_K[a if b == "Al" else b] + 100
    T = np.arange(500.0, top + 1, 10.0)
    X = np.linspace(1e-5, 1 - 1e-5, 801)
    s = np.r_[1e-6, 1e-4, 1e-3, np.arange(0.004, 0.1, 0.004), np.arange(0.1, 0.9, 0.02), np.arange(0.9, 0.998, 0.004), 1 - 1e-3, 1 - 1e-4, 1 - 1e-6]
    parts = []                                     # phase, sublattices, mixtures, x, G(T)

    def add(ph, subs, u=None):
        pts, u = _binary_points(subs, X, s, u)
        r = calc(db, comps, ph, T=T, P=101325, N=1, points=pts, output="GM")
        parts.append((ph, subs, u, r.X.sel(component=hi).values.reshape(len(T), -1)[0], r.GM.values.reshape(len(T), -1)))

    for ph, d in db.phases.items():
        if ph in ({"A2_BCC", "BCC_A2"} if al else {"A2_BCC", "B2_BCC"}):
            continue
        subs = [sorted({str(z.name) for z in sub} & set(comps)) for sub in d.constituents]
        if all(subs):
            add(ph, subs)
    hulls = _hulls(parts)
    if al:                                         # finer steps around the stable states of phases with two mixing sublattices
        for k, (ph, subs, u, *_) in enumerate(list(parts)):
            if u.shape[1] != 2:
                continue
            use = {tuple(np.round(u[n] / 0.0025).astype(int)) for h in hulls for q, n, _ in h if q == k}
            near = {(a_ + i, b_ + j) for a_, b_ in use for i in range(-8, 9) for j in range(-8, 9)}
            near = np.array(sorted(q for q in near if 0 < min(q) and max(q) < 400)).reshape(-1, 2) * 0.0025
            pure = [(round(u[n, 0] + i * 0.0025 * c, 6), round(u[n, 1] + i * 0.0025 * (1 - c), 6)) for n in {n for h in hulls for q, n, _ in h if q == k}
                    for i in range(-8, 9) for c in (0, 1) if min(u[n, c], 1 - u[n, c]) < 0.0025]           # one sublattice almost pure: keep it and change the other
            near = np.vstack([near] + [np.array([q for q in sorted(set(pure)) if 0 < min(q) and max(q) < 1]).reshape(-1, 2)])
            if len(near):
                add(ph, subs, near)
        hulls = _hulls(parts)

    def name(q, n):
        ph, _, u = parts[q][:3]
        return "B2" if ph == "B2_BCC" and abs(u[n, 0] - u[n, 1]) > cs.B2_ORDER else phase_name(ph)

    rows = []
    for t, h in zip(T, hulls):
        h = [(name(q, n), x) for q, n, x in h]
        for (p, x0), (q, x1) in zip(h[:-1], h[1:]):
            if p != q and x1 - x0 > 1e-4 or x1 - x0 > 0.03:
                rows += [(t, p, round(100 * x0, 2)), (t, q, round(100 * x1, 2))]
    d = pd.DataFrame(rows, columns=["T_K", "phase", "x"])
    if a.upper() == hi:
        d["x"] = 100 - d.x
    return d


# Table S7 of the paper, shortened
RELIABILITY = [
    ("Is the alloy single bcc at a given temperature?", "good", "82 of 92 heat-treated states right"),
    ("At which temperature does the single-bcc range end?", "fair", "inside the measured limits for 9 of 12 alloys; the others are off by up to 109 K"),
    ("Which second phase forms?", "poor", "right in 18 of 41 multiphase states; Laves phases with V or W are often missed"),
    ("When does the alloy begin to melt?", "fair", "58 K too low on average in Nb–Ti–Zr, up to 150 K in Nb-rich alloys"),
    ("When is it fully molten?", "hardly tested", "one reliable measurement, 162 K below the calculated value"),
    ("Is a cast alloy single bcc?", "fair", "57 of 62 alloys, but 13 of 22 newer ones"),
]

# alloys with Al (Section 3.7)
RELIABILITY_AL = [
    ("Is the alloy a single phase (bcc or B2)?", "fair without Zr, poor with Zr", "31 of 39 and 48 of 69 heat-treated states right; always the more frequent answer: 20 and 49"),
    ("Is B2 present?", "poor", "found in 3 of 22 states that contain it; no false alarm in 10 others"),
    ("Which phases form?", "poor", "all phases right in 42 of 93 states; always “one bcc phase”: 36"),
    ("Ternary systems with Al", "fair", "151 of 248 measured phase sets right; most of these data were used to build the database"),
    ("Melting temperatures, cast alloys", "not tested", "no forecast for cast alloys with Al is given"),
]
