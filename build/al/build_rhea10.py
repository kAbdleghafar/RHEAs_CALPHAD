"""
Build RHEA10-SGTE: RHEA9-SGTE plus aluminium.

    python build_rhea10.py RHEA9.tdb SGTE_DATASET_DIR OUT.tdb

RHEA9-SGTE.tdb is read as it is; nothing in it is changed, parameters are only added:
  * nine Al binaries of the SGTE collection (SELECTION); isostructural compounds of different binaries are merged into one phase (MERGE);
  * endmembers that no binary describes are estimated: Laves phases by the convention of build_rhea9.py; sigma with several metals from the binaries and Al-Nb-Ti;
    other merged compounds +EST_IM J per mole of atoms above the pure elements in their reference states;
  * B2 ordering of bcc (phase B2_BCC with the disordered part A2_BCC, a copy of BCC_A2), from B2_CSV. Use B2_BCC in place of BCC_A2 when ordering is wanted.
Ternary parameters of Al-Nb-Ti (Witusiewicz et al. 2009, Appendix A) Al-Cr-Nb (He and Stein 2010, alcrnb/README.md), Al-Cr-Ti (Witusiewicz et al. 2015, alcrti/README.md),
Al-Mo-Ti and Al-Ta-Ti (Witusiewicz et al. 2018 and 2011, almoti_altati/README.md), Al-Cr-Ta (Xia et al. 2024, alcrta/README.md), Al-Nb-Zr (Ye et al. 2026) and Al-Ti-Zr
(Wang et al. 2020, fitted to Kahrobaee et al. 2022; both alnbzr_altizr/README.md), Al-Mo-Zr (Chen et al. 2026) and Laves phases of Al-V-Zr (fitted to Giesselmann et al. 2025; both
alvzr_almozr/README.md) from TERNARY_CSV; no other ternary with Al.
"""
import csv
import datetime
import itertools
import os
import sys

import symengine
from pycalphad import Database, variables as v
from pycalphad.io.database import Phase
from pycalphad.variables import Species

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from build_rhea9 import EST_CROSS, ghser, header_reference, same_but_range, same_expr, span  # noqa: E402

SELECTION = {"Al-Cr": "AlCr-15Wit", "Al-Hf": "AlHf-02Wan", "Al-Mo": "AlMo-10Cup", "Al-Nb": "AlNb-09Wit", "Al-Ta": "AlTa-10Wit",
             "Al-Ti": "AlTi-08Wit", "Al-V": "AlV-18Ber", "Al-W": "AlW-17Wan", "Al-Zr": "AlZr-20Lon"}
TERNARY_CSV = os.path.join(HERE, "al_ternary_parameters.csv")
B2_CSV = os.path.join(HERE, "b2_parameters.csv")
D88_FIT = os.path.join(HERE, "alnbzr_altizr", "d88_fit.csv")
LAVES_CSV = os.path.join(HERE, "dft", "laves_al.csv")
AL3M5_CSV = os.path.join(HERE, "dft", "al3m5.csv")
SHARED = {"LIQUID", "BCC_A2", "FCC_A1", "HCP_A3"}
SKIP = {"A2_BCC", "B2_BCC"}
# Parameters changed against the source dataset (build/al/README.md, "Al-Ta"): (dataset, phase, constituents, order): new expression
# bcc: DFT; hcp (metastable): the value of the ternary assessment Al-Ta-Ti of the same authors (almoti_altati/README.md)
CHANGED = {("AlTa-10Wit", "BCC_A2", "AL,TA:VA", 0): -60000 + 26 * v.T, ("AlTa-10Wit", "HCP_A3", "AL,TA:VA", 0): -111000 + 36.6 * v.T}
# ternary phases: site ratio
TERNARY_PHASES = {"TAU_L12": (0.25, 0.08, 0.67), "AL6MOTI3": (3.0, 1.0, 6.0), "ALTATI2_O": (0.75, 0.25), "TI3TAAL2_B82": (3.0, 1.0, 2.0), "TAU1": (4.0, 2.0, 7.0), "ALMO4ZR9": (1.0, 4.0, 9.0), "TAU_ALTAV": (0.54, 0.323, 0.137)}
# new name: site ratio, source phases. A source phase may have its sublattices in another order and be written for another number of atoms.
MERGE = {
    "AL3M_D022": ((3, 1), ["AL3NB_D022", "AL3TI_D022", "AL3TA_D022", "AL3M_D022", "AL3HF_D022"]),
    "AL3M_D023": ((3, 1), ["AL3HF_D023", "AL3ZR_D023"]),
    "ALM3_A15": ((1, 3), ["ALMO3_A15", "ALNB3_A15", "ALV3_A15"]),
    "ALM_B33": ((1, 1), ["ALHF_B33", "ALZR_B33"]),
    "AL3M2": ((3, 2), ["AL3HF2", "AL3ZR2"]),
    "AL2M3": ((2, 3), ["AL2HF3", "AL2ZR3"]),
    "AL3M4": ((3, 4), ["AL3HF4", "AL3ZR4"]),
    "AL12M": ((12, 1), ["AL12MO", "AL12W"]),
    "AL5M": ((5, 1), ["AL5MO", "AL5W"]),
    "AL4M": ((4, 1), ["AL4MO", "AL4W"]),
    "C14_LAVES": ((2, 1), ["AL2HF_C14", "AL2ZR_C14"]),
}
NEW = {old: new for new, (_, olds) in MERGE.items() for old in olds}
# The pure-Al endmember of A15 differs between the datasets. The value of this dataset is used; in the others the difference D is moved into L0(ALM3_A15,AL:AL,M). The
# error left is D*y'(Al)*y''(Al)^2, small because the second sublattice holds little Al.
A15_REFERENCE = "AlNb-09Wit"
EST_IM = 10000.0
# G(AL2TI,TI:NB) of Al-Nb-Ti is 100 J per mole of atoms above the pure elements in the source: Al2Ti without Al became stable in Nb-Ti (README.md, "Repair")
EST_RAISED = 5000
RAISED = [("AL2TI", "TI:NB")]
EST_D019_ZR = 48000         # J per mole of the other metal
RNG = symengine.And(v.T >= 298.15, v.T < 6000)
NONE = Species(None)


def key(rec):
    return rec["phase_name"], rec["constituent_array"], rec["parameter_type"], rec["parameter_order"], rec.get("diffusing_species")


def scaled(expr, f):
    if f == 1:
        return expr
    if isinstance(expr, symengine.Piecewise):
        a = expr.args
        return symengine.Piecewise(*[(symengine.Integer(0) if c == symengine.true else f * e, c) for e, c in zip(a[0::2], a[1::2])])
    return f * expr


def layout(name, ph):
    """(new phase name, site ratios, sublattice order, factor on the Gibbs energy) of a source phase."""
    if name not in NEW:
        return name, tuple(ph.sublattices), tuple(range(len(ph.sublattices))), 1
    new = NEW[name]
    sites = MERGE[new][0]
    order = tuple(range(len(sites)))
    if len(ph.sublattices) == 2 and {s.name for s in ph.constituents[0]} != {"AL"} and {s.name for s in ph.constituents[1]} == {"AL"}:
        order = (1, 0)
    src = [ph.sublattices[i] for i in order]
    f = sites[0] / src[0]
    assert all(abs(q * f - s) < 1e-9 for q, s in zip(src, sites)), (name, src, sites)
    return new, tuple(float(s) for s in sites), order, (int(round(f)) if abs(f - round(f)) < 1e-9 else f)


def simple(expr):
    """The expression of a one-branch Piecewise."""
    a = expr.args
    assert len(a) == 4 and a[2] == 0, expr
    return a[0]


def harmonise_a15(src, name, ref):
    """{(phase, constituents, type, order): new expression} for the A15 phase of a dataset."""
    for p in src.phases:
        if NEW.get(p) != "ALM3_A15":
            continue
        rec = {(":".join(",".join(sorted(s.name for s in c)) for c in r["constituent_array"]), r["parameter_order"]): r for r in src._parameters.all() if r["phase_name"] == p}
        m = (set(name.split("-")[0].upper().split("AL")) - {""}).pop()
        d = symengine.expand(simple(rec["AL:AL", 0]["parameter"]) - ref)
        k = f"AL:AL,{m}", 0
        old = simple(rec[k]["parameter"]) if k in rec else 0
        rec["AL:AL", 0]["parameter"] = symengine.Piecewise((ref, RNG), (0, True))
        if k in rec:
            rec[k]["parameter"] = symengine.Piecewise((old + d, RNG), (0, True))
            extra = []
        else:
            al, mm = [next(s for s in src.species if s.name == e) for e in ("AL", m)]
            extra = [{"phase_name": p, "constituent_array": ((al,), (al, mm)), "parameter_type": "L", "parameter_order": 0,
                      "parameter": symengine.Piecewise((old + d, RNG), (0, True)), "diffusing_species": NONE, "reference": "harmonised"}]
        return p, list(rec.values()) + extra, d
    return None, [], 0


def main(base_path, sgte, out):
    db = Database(base_path)
    params = {key(r): dict(r) for r in db._parameters.all()}
    base_keys = set(params)
    source, refs, notes, a15, n_changed = {}, {}, [], [], 0
    r = Database(os.path.join(sgte, A15_REFERENCE + ".tdb"))
    a15_ref = next(simple(q["parameter"]) for q in r._parameters.all() if NEW.get(q["phase_name"]) == "ALM3_A15"
                   and all({s.name for s in c} == {"AL"} for c in q["constituent_array"]))
    for system, name in SELECTION.items():
        path = os.path.join(sgte, name + ".tdb")
        src = Database(path)
        refs[system] = (name, header_reference(path))
        db.elements |= src.elements
        db.species |= src.species
        for s, e in src.symbols.items():
            if s in db.symbols and not same_expr(db.symbols[s], e):
                raise SystemExit(f"symbol {s} differs in {name}")
            db.symbols.setdefault(s, e)
        maps = {}
        for p, ph in src.phases.items():
            if p in SKIP:
                continue
            new, sites, order, f = maps[p] = layout(p, ph)
            cons = tuple(frozenset(ph.constituents[i]) for i in order)
            if new in db.phases:
                old = db.phases[new]
                if tuple(old.sublattices) != sites:
                    raise SystemExit(f"{new}: site ratios differ in {name}: {old.sublattices} {sites}")
                old.constituents = tuple(frozenset(a) | b for a, b in zip(old.constituents, cons))
            else:
                q = Phase()
                q.name, q.constituents, q.sublattices, q.model_hints = new, cons, sites, dict(ph.model_hints)
                db.phases[new] = q
        records = [dict(r) for r in src._parameters.all()]
        for r in records:
            c = ":".join(",".join(sorted(s.name for s in q)) for q in r["constituent_array"])
            if r["parameter_type"] == "L" and (name, r["phase_name"], c, r["parameter_order"]) in CHANGED:
                r["parameter"] = symengine.Piecewise((CHANGED[name, r["phase_name"], c, r["parameter_order"]], RNG), (0, True))
                n_changed += 1
        pa, recs, d = harmonise_a15(src, name, a15_ref)
        if pa and abs(float(d.subs({v.T: 1000}))) > 1e-9:
            records = [r for r in records if r["phase_name"] != pa] + recs
            a15.append(f"{name}: {d}")
        for r in records:
            if r["phase_name"] in SKIP:
                continue
            new, _, order, f = maps[r["phase_name"]]
            r = dict(r)
            r["phase_name"] = new
            r["constituent_array"] = tuple(r["constituent_array"][i] for i in order)
            r["parameter"] = scaled(r["parameter"], f)
            k = key(r)
            if k in params:
                if same_expr(params[k]["parameter"], r["parameter"]):
                    continue
                if same_but_range(params[k]["parameter"], r["parameter"]):
                    if k not in base_keys and span(r["parameter"])[1] - span(r["parameter"])[0] > span(params[k]["parameter"])[1] - span(params[k]["parameter"])[0]:
                        params[k] = r
                    notes.append(str(k[:2]))
                    continue
                raise SystemExit(f"parameter {k} differs in {name}")
            params[k] = r
            source[k] = name

    assert n_changed == len(CHANGED)
    sp = {s.name: s for s in db.species}

    def add(phase, arr, value, src_name, ptype="G", order=0):
        k = (phase, tuple(tuple(sp[e] for e in s) for s in arr), ptype, order, NONE)
        if k in params:
            return 0
        params[k] = {"phase_name": phase, "constituent_array": k[1], "parameter_type": ptype, "parameter_order": order,
                     "parameter": symengine.Piecewise((value, RNG), (0, True)), "diffusing_species": NONE, "reference": "EST"}
        source[k] = src_name
        return 1

    fun = {n: symengine.Symbol(n) for n in ("GHSERAL", "GHSERNB", "GHSERTI", "GBCCTI", "GHCPAL", "GHSERCR", "GHSERTA", "GHSERVV", "GFCCTI", "GHSERMO", "GHSERZR")}
    fun["GHCPCR"], fun["GFCCCR"] = fun["GHSERCR"] + 4438, fun["GHSERCR"] + 7284 + 0.163 * v.T
    fun["GHCPNB"] = 10000 + 2.4 * v.T + fun["GHSERNB"]
    for p, sites in TERNARY_PHASES.items():
        q = Phase()
        q.name, q.sublattices, q.model_hints, q.constituents = p, sites, {}, tuple(frozenset() for _ in sites)
        db.phases[p] = q
    n_tern = 0
    for row in csv.DictReader(open(TERNARY_CSV)):
        if row["status"] != "adopted" or os.environ.get("RHEA10_NO_TERNARY"):
            continue
        arr = tuple(tuple(sorted(c.split(","))) for c in row["constituents"].split(":"))
        ph = db.phases[row["phase"]]
        ph.constituents = tuple(frozenset(a) | {sp[e] for e in b} for a, b in zip(ph.constituents, arr))
        e = symengine.sympify(row["value"]).xreplace({symengine.Symbol("T"): v.T, **{symengine.Symbol(n): f for n, f in fun.items()}})
        if not add(row["phase"], arr, float(row["factor"]) * e if row["factor"] != "1" else e, row["source"], row["type"], int(row["order"])):
            raise SystemExit(f"ternary parameter already present: {row}")
        n_tern += 1

    # sigma: endmembers with two or three metals. Nb and Ta: mean of the endmembers with one metal, weighted with the sites (Nb2Al and Ta2Al are isostructural).
    # With Ti or Zr: the value of Al-Nb-Ti or Al-Nb-Zr (excess over the elements) with Ta in place of Nb.
    n_est = {}
    ph = db.phases["SIGMA_D8B"]
    sites = [int(q) for q in ph.sublattices]

    def excess(c):
        k = ("SIGMA_D8B", tuple((sp[e],) for e in c), "G", 0, NONE)
        if k not in params:
            return None
        return symengine.expand(params[k]["parameter"].args[0] - sum(n * ghser(e) for n, e in zip(sites, c)))

    known = {c: excess(c) for c in itertools.product(["AL", "NB", "TA", "TI", "ZR"], repeat=3)}
    n_sigma = 0
    for c, e in known.items():
        metals = {q for q in c if q != "AL"}
        if e is not None or not metals or c[1] not in {q.name for q in ph.constituents[1]}:
            continue
        if metals == {"NB", "TA"}:
            w = {x: sum(n for n, q in zip(sites, c) if q == x) for x in metals}
            one = {x: known[tuple(q if q == "AL" else x for q in c)] for x in metals}
            e = None if None in one.values() else sum(w[x] * one[x] for x in metals) / sum(w.values())
        elif "TA" in metals:                               # with Ti or Zr: Nb in place of Ta
            e = known.get(tuple("NB" if q == "TA" else q for q in c))
        if e is not None:
            n_sigma += add("SIGMA_D8B", tuple((q,) for q in c), sum(n * ghser(q) for n, q in zip(sites, c)) + e, "estimate (sigma, mean of Nb and Ta, Al-Nb-Ti or Al-Nb-Zr)")
    n_est["SIGMA_D8B from Al-Nb, Al-Ta, Al-Nb-Ti"] = n_sigma
    # Al on the small site of the Laves phases from DFT (dft/laves_al.csv, C15, used for C14, C15 and C36): endmembers Al2X and the regular interactions Cr-Al and V-Al.
    # Entropy: per mole of atoms that of the assessed Al3X (D0_22) with the same X; without it Al2Nb and Al2Ti would appear in the binaries.
    # Al2Zr and Al2Hf: the assessed C14 value, +3000 J/mol of formula in C15 and C36 (C14 is the measured form). X without a half-filled cell: mean of the
    # calculated ones of the same group. (Cr,Al)2Ta in C14: 24Xia (alcrta/README.md).
    n_lav = 0
    if os.path.exists(LAVES_CSV):
        rl = {r["cell"]: r for r in csv.DictReader(open(LAVES_CSV))}
        c14 = {x: params[("C14_LAVES", ((sp["AL"],), (sp[x],)), "G", 0, NONE)]["parameter"].args[0] for x in ("ZR", "HF")}
        ts = {}
        for x in ("NB", "TA", "TI", "V"):
            k = ("AL3M_D022", ((sp["AL"],), (sp[x],)), "G", 0, NONE)
            ts[x] = float(symengine.expand(params[k]["parameter"].args[0] - 3 * ghser("AL") - ghser(x)).diff(v.T)) / 4
        print("entropy term of Al3X, J/mol of atoms/K:", {x: round(q, 2) for x, q in ts.items()})
        ints = {}
        for c, r in rl.items():
            if r["L_J_per_formula"]:
                ints.setdefault(c.split("2")[0].upper(), {})[c.split("2")[2].split("_")[0].upper()] = float(r["L_J_per_formula"])
        group = {"TI": "TI ZR HF", "ZR": "TI ZR HF", "HF": "TI ZR HF", "V": "V NB TA", "NB": "V NB TA", "TA": "V NB TA"}
        def laves_int(w, x):                              # own cell, else the mean of the cells of the same group, else of all
            g = [w[q] for q in group[x].split() if q in w] or list(w.values())
            return w.get(x, sum(g) / len(g))
        for p in ("C14_LAVES", "C15_LAVES", "C36_LAVES"):
            has = {q.name for c in db.phases[p].constituents for q in c}
            for x in ("NB", "TA", "TI", "V", "ZR", "HF"):
                if x not in has:
                    continue
                k = (p, ((sp["AL"],), (sp[x],)), "G", 0, NONE)
                val = c14[x] + 3000 if x in c14 else 2 * ghser("AL") + ghser(x) + round(3000 * float(rl[f"Al2{x.capitalize()}_C15"]["E_f"])) + round(3 * ts[x], 3) * v.T
                # an endmember from a ternary assessment (Al2Nb, Al2Ti) stays; the interaction is then changed by 2*(DFT - assessed), so that the half-filled cell keeps its DFT energy
                shift = 2 * symengine.expand(val - params[k]["parameter"].args[0]) if k in params and x not in c14 else 0
                n_lav += add(p, (("AL",), (x,)), val, "DFT (this work)" if x not in c14 else "assessed C14 + 3000")
                for m, w in ints.items():
                    if x != m and m in has:
                        n_lav += add(p, (tuple(sorted(("AL", m))), (x,)), round(laves_int(w, x)) + shift, "DFT (this work)", "L", 0)
    n_est["Laves with Al from DFT"] = n_lav
    for p, ph in db.phases.items():                       # Laves: all metals and Al on both sublattices
        if "LAVES" in p:
            els = sorted({s.name for c in ph.constituents for s in c} | {"AL"})
            ph.constituents = tuple(frozenset(sp[e] for e in els) for _ in ph.constituents)
            n_est[p] = sum(add(p, ((i,), (j,)), 3 * ghser(i) + 15000 if i == j else 2 * ghser(i) + ghser(j) + EST_CROSS, "estimate (convention)")
                           for i in els for j in els)
    # Zr3Zr of D0_19 is hcp Zr + 25 J/mol of atoms (20Wan), so another metal must not dissolve in it more easily than in hcp Zr (Nb, Ta, Mo: 37-48 kJ/mol at infinite dilution
    # in RHEA9). With the general estimate, 40 kJ per formula, D0_19 without Al was stable in place of hcp. Ti-Zr is assessed.
    n_est["ALTI3_D019"] = 0
    for x in sorted(s.name for s in db.phases["ALTI3_D019"].constituents[0]):
        if x not in ("AL", "TI", "ZR") and "ZR" in {s.name for s in db.phases["ALTI3_D019"].constituents[0]}:
            for c, n in (((x, "ZR"), 1), (("ZR", x), 3)):
                n_est["ALTI3_D019"] += add("ALTI3_D019", tuple((e,) for e in c), ghser(c[0]) + 3 * ghser(c[1]) + EST_D019_ZR * n, "estimate (as hcp Zr)")
    for p in list(MERGE) + ["SIGMA_D8B", "AL2TI", "AL3TI_LT", "AL5TI2", "AL5TI3", "ALTI3_D019", "ALTI_L10", *TERNARY_PHASES]:      # other compounds of several systems
        if "LAVES" in p:
            continue
        ph = db.phases[p]
        combos = itertools.product(*[sorted(s.name for s in c) for c in ph.constituents])
        n_est[p] = n_est.get(p, 0) + sum(add(p, tuple((e,) for e in c), sum((int(s) if s == int(s) else s) * ghser(e) for s, e in zip(ph.sublattices, c)) + EST_IM * round(sum(ph.sublattices)), "estimate (compound)")
                       for c in combos)

    # Al3M5, D8_8: (Al)3(M)2(M)3 with M = Hf, Nb, Ta, Ti, Zr, from DFT (dft/al3m5.csv). The difference between the assessed and the DFT energy of Al3Zr5 (D8_m) and the
    # entropy term of the assessment belong to Al-Zr and enter with the share of Zr. Pairs without DFT: E(a,b) = E(a,Zr) + E(Zr,b) - E(Zr,Zr).
    n_m5 = 0
    if os.path.exists(AL3M5_CSV):
        q = Phase()
        q.name = "AL3M5_D88"
        q.model_hints = {}
        d = {r["cell"]: r for r in csv.DictReader(open(AL3M5_CSV))}
        E = {(r["M_4d"].upper(), r["M_6g"].upper()): float(r["E_HSER"]) for c, r in d.items() if c.endswith("D88")}
        ms = [e for e in ("HF", "NB", "TA", "TI", "ZR") if (e, "ZR") in E and ("ZR", e) in E]
        q.sublattices, q.constituents = (3.0, 2.0, 3.0), (frozenset([sp["AL"]]), frozenset(sp[e] for e in ms), frozenset(sp[e] for e in ms))
        db.phases[q.name] = q
        k = ("AL3ZR5_D8M", ((sp["AL"],), (sp["ZR"],)), "G", 0, NONE)
        ref = symengine.expand(params[k]["parameter"].args[0] - 3 * ghser("AL") - 5 * ghser("ZR"))      # per 8 atoms
        off = ref - 8000 * float(d["Al3Zr5_D8m"]["E_HSER"])
        fit = {} if os.environ.get("RHEA10_NO_TERNARY") else {(r["constituents"], int(r["order"])): (symengine.sympify(r["value"]).xreplace({symengine.Symbol("T"): v.T}), r["source"]) for r in csv.DictReader(open(D88_FIT))}
        for a in ms:
            for b in ms:
                e = E.get((a, b), E[a, "ZR"] + E["ZR", b] - E["ZR", "ZR"])
                n_zr = 2 * (a == "ZR") + 3 * (b == "ZR")
                x = fit.pop((f"AL:{a}:{b}", 0), None)     # correction from the measured ternary diagrams (alnbzr_altizr)
                n_m5 += add(q.name, (("AL",), (a,), (b,)), 3 * ghser("AL") + 2 * ghser(a) + 3 * ghser(b) + round(8000 * e) + symengine.Rational(n_zr, 5) * off + (x[0] if x else 0),
                            ("DFT (this work)" if (a, b) in E else "DFT, additive (this work)") + (" + " + x[1] if x else ""))
        for (c, o), (e, t) in fit.items():
            n_m5 += add(q.name, tuple(tuple(k.split(",")) for k in c.split(":")), e, t, "L", o)

    n_b2 = 0
    if os.path.exists(B2_CSV):                            # ordered bcc
        for p in ("A2_BCC", "B2_BCC"):
            q = Phase()
            q.name = p
            q.model_hints = {**db.phases["BCC_A2"].model_hints, "ordered_phase": "B2_BCC", "disordered_phase": "A2_BCC"}
            m, va = db.phases["BCC_A2"].constituents
            q.sublattices, q.constituents = ((1.0, 3.0), (m, va)) if p == "A2_BCC" else ((0.5, 0.5, 3.0), (m, m, va))
            db.phases[p] = q
        for k, r in list(params.items()):
            if k[0] == "BCC_A2":
                params[("A2_BCC",) + k[1:]] = {**r, "phase_name": "A2_BCC"}
                source[("A2_BCC",) + k[1:]] = source.get(k, "RHEA9-SGTE")
        for row in csv.DictReader(open(B2_CSV)):
            if row["status"] != "adopted":
                continue
            e = symengine.sympify(row["value"]).xreplace({symengine.Symbol("T"): v.T})
            a, b = row["elements"].split(":")
            a, b = tuple(sorted(a.split(","))), tuple(sorted(b.split(",")))
            for arr in sorted({(a, b, ("VA",)), (b, a, ("VA",))}):
                n_b2 += add("B2_BCC", arr, e, row["source"], row["type"], int(row["order"]))

    for p, c in RAISED:
        k = (p, tuple((sp[e],) for e in c.split(":")), "G", 0, NONE)
        e = params[k]["parameter"]
        params[k] = {**params[k], "parameter": symengine.Piecewise((symengine.expand(simple(e) + EST_RAISED * round(sum(db.phases[p].sublattices))), RNG), (0, True))}
        source[k] += " + 5 kJ/mol of atoms"
    assert all(k in params for k in base_keys)
    # an undefined function counts as zero in pycalphad, without a message
    undefined = {x.name for r in params.values() for x in symengine.sympify(r["parameter"]).free_symbols if x.name not in db.symbols and x.name not in ("T", "P")}
    if undefined:
        raise SystemExit(f"undefined functions: {sorted(undefined)}")
    from tinydb import TinyDB
    from tinydb.storages import MemoryStorage
    db._parameters = TinyDB(storage=MemoryStorage).table("params")
    for r in params.values():
        db._parameters.insert(r)
    tmp = out + ".tmp"
    db.to_file(tmp, fmt="tdb", if_exists="overwrite")
    body = open(tmp).read()
    os.remove(tmp)
    # to_file() leaves out parameters that name no element (all sublattices *), here TC and BMAGN of AlCr2: written in the form of the source
    lost = [k for k in params if all(s.name == "*" for q in k[1] for s in q)]
    for k in lost:
        p = params[k]["parameter"]
        body = body.rstrip() + f"\nPARAMETER {k[2]}({k[0]},{':'.join('*' for _ in k[1])};{k[3]}) 0.01 {float(p.args[0]) if p.args else float(p)}; , N !\n"
    hdr = ["$ " + "=" * 70, "$  RHEA10-SGTE: RHEA9-SGTE extended with aluminium (Al-Cr-Hf-Mo-Nb-Ta-Ti-V-W-Zr)",
           f"$  Built {datetime.date.today().isoformat()} by build/al/build_rhea10.py from RHEA9-SGTE.tdb and",
           "$    B. Hallstedt, The SGTE collection of binary datasets,", "$    Calphad 89 (2025) 102833, doi:10.1016/j.calphad.2025.102833",
           "$  Licence: CC BY 4.0 (as the source). Cite Hallstedt (2025) and every binary",
           "$  assessment listed below and in the header of RHEA9-SGTE.tdb.", "$", "$",
           "$  READ THIS FIRST. This is a first extension and much less reliable than RHEA9-SGTE. For alloys with", "$  four or more elements it tells a single bcc phase from several phases correctly in 73 % of 108 measured",
           "$  states (a fixed answer: 64 %), and it finds B2 in only 3 of 22. Use RHEA9-SGTE for alloys without Al.", "$  For alloys with Al use the phase B2_BCC (with its disordered part A2_BCC) in place of BCC_A2.", "$",
           "$  All parameters of RHEA9-SGTE are kept unchanged. Added:"]
    hdr += [f"$    {s:6s} {n:12s} {r}" for s, (n, r) in refs.items()]
    hdr += ["$  Changed against the dataset (this work, build/al/README.md): L0(BCC_A2,AL,TA:VA) = -60000+26*T, was -578.9 (DFT);","$    L0(HCP_A3,AL,TA:VA) = -111000+36.6*T, was -578.9 (metastable; Al-Ta-Ti of the same authors)"]
    hdr += ["$  Merged compounds (new name = source phases):"] + [f"$    {n} = {', '.join(o)}" for n, (_, o) in MERGE.items()]
    hdr += [f"$  Estimated endmembers: {', '.join(f'{p} {n}' for p, n in n_est.items() if n)}",
            f"$    Laves: 3*GHSER_i+15000 and 2*GHSER_i+GHSER_j+{EST_CROSS}; others: +{EST_IM:.0f} J per mole of atoms",
            f"$  Raised by {EST_RAISED} J per mole of atoms (100 above the pure elements in the source; Al2Ti without Al became stable in Nb-Ti):",
            *(f"$    G({p},{c})" for p, c in RAISED),
            f"$  AL3M5_D88 (Al3Zr5 with Hf, Nb, Ta, Ti): {n_m5} endmembers from DFT (build/al/dft/al3m5.csv, this work)",
            f"$  Pure-Al endmember of ALM3_A15 from {A15_REFERENCE}; difference moved into L0(AL:AL,M) for {'; '.join(a15)}",
            f"$  B2 ordering parameters: {n_b2} (build/al/b2_parameters.csv)", f"$  Parameters of Al-Nb-Ti, Al-Cr-Nb, Al-Cr-Ti, Al-Cr-Ta, Al-Mo-Ti, Al-Ta-Ti, Al-Nb-Zr, Al-Ti-Zr, Al-Mo-Zr and Al-V-Zr: {n_tern} (V.T. Witusiewicz et al., J. Alloys Compd. 472 (2009) 133-161;",
            "$    Al-Cr-Ti: V.T. Witusiewicz et al., J. Alloys Compd. 644 (2015) 939-958, adapted to this Cr-Ti;", "$    C. He, F. Stein, Int. J. Mat. Res. 101 (2010) 1369-1375, bcc and liquid adapted to this Al-Cr;",
            "$    Al-Mo-Ti: V.T. Witusiewicz et al., J. Alloys Compd. 749 (2018) 1071-1091, adapted to this Al-Mo and Mo-Ti;",
            "$    Al-Cr-Ta: X. Xia et al., J. Alloys Compd. 980 (2024) 173607, adapted to this bcc Al-Ta and Al-Cr;",
            "$    Al-Ta-Ti: V.T. Witusiewicz et al., Intermetallics 19 (2011) 234-259, adapted to this Al-Ta;",
            "$    Al-Nb-Zr: L. Ye et al., J. Alloys Compd. 1080 (2026) 190801, adapted to this Al-Zr; AL3M5_D88 partly fitted to its tie-lines;",
            "$    Al-Ti-Zr: J. Wang et al., Calphad 70 (2020) 101801, adapted to this Al-Zr; bcc and C14 partly fitted to Z. Kahrobaee et al., Crystals 12 (2022) 1184;",
            "$    Al-Mo-Zr: X. Chen et al., J. Alloys Compd. 1076 (2026) 189395, adapted to these binaries, four constants fitted to its alloys (build/al/alvzr_almozr);",
            "$    Al-V-Zr: only the Laves phases, fitted to E. Giesselmann et al., Chem. Eur. J. 31 (2025) e202404248 (build/al/alvzr_almozr);",
            "$    Al-Ta-Zr: no data, estimated from Al-Nb-Zr (build/al/alnbzr_altizr);",
            "$    build/al/al_ternary_parameters.csv). All other ternaries with Al: Muggianu extrapolation only", "$ " + "=" * 70]
    open(out, "w").write("\n".join(hdr) + "\n" + body)
    names = lambda a: tuple(tuple(sorted(x.name for x in q)) for q in a)
    want = sorted((k[0], names(k[1]), k[2], k[3]) for k in params)
    have = sorted((p["phase_name"], names(p["constituent_array"]), p["parameter_type"], p["parameter_order"]) for p in Database(out)._parameters.all())
    if want != have:
        sys.exit(f"parameters lost or changed in writing: {sorted(set(want) ^ set(have))[:10]}")
    with open(os.path.splitext(out)[0] + "_provenance.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["phase", "constituents", "type", "order", "source"])
        for k in params:
            w.writerow([k[0], ":".join(",".join(sorted(s.name for s in q)) for q in k[1]), k[2], k[3], source.get(k, "RHEA9-SGTE")])
    print(f"wrote {out}: {len(db.elements) - 1} elements, {len(db.phases)} phases, {len(params)} parameters ({len(base_keys)} from RHEA9)")
    print("estimated endmembers:", n_est, " ternary:", n_tern, " Al3M5:", n_m5, " B2 parameters:", n_b2, " range-only differences:", len(notes))


if __name__ == "__main__":
    main(*sys.argv[1:4])
