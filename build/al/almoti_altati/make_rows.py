"""
Ternary parameters of Al-Mo-Ti and Al-Ta-Ti from the supplementary files of
  V.T. Witusiewicz et al., J. Alloys Compd. 749 (2018) 1071, doi:10.1016/j.jallcom.2018.03.283 (18Wit)
  V.T. Witusiewicz et al., Intermetallics 19 (2011) 234, doi:10.1016/j.intermet.2010.10.002 (11Wit)
and of Al-Cr-Ta from Table 2 of X. Xia et al., J. Alloys Compd. 980 (2024) 173607, doi:10.1016/j.jallcom.2024.173607 (24Xia; SOURCE.tdb from ../alcrta/make_source.py)
in the form of ../al_ternary_parameters.csv and ../b2_parameters.csv.

    python make_rows.py 18Wit|11Wit|24Xia SOURCE.tdb RHEA10_BEFORE.tdb RHEA10_BEFORE_provenance.csv [write]

Rules (README.md; nothing is fitted):
  * a parameter that RHEA10 already has (from a binary or an earlier ternary) is not replaced; estimates of RHEA10 are;
  * solution phases: for a binary a-b with D = L0 source - L0 RHEA10 the ternary orders of a and b get 4*D and the order of the third element c gets D. The energy then stays as published at the
    equimolar composition and, to first order, near pure c (alcrnb and alcrti used 3*D on all three, which is right only at the equimolar composition);
  * compounds: L0(a,b) on one sublattice gets 2*sum(G source - G RHEA10 of the two endmembers): the energy of the half-filled cell stays as published.
  * Al3Mo in the two Al3Ti structures exists only in the ternary description: it is moved with the stable Al3Mo (D = G source - G RHEA10 of AL3MO), so that its distance to the measured
    compound stays as published; L0(Al:Mo,Ti) and L0(Al,Ti:Mo) get 2*D by the rule above;
  * the binary Al-Ta hcp interaction of 11Wit (metastable, CHANGED in build_rhea10.py) is taken over, so hcp needs no correction there; the fcc ternary term is zero in both sources.
"""
import csv
import os
import re
import sys
import warnings

import symengine
from pycalphad import Database, variables as v

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
TAG, SRC, OLD, PROV = sys.argv[1:5]
# source phase: (RHEA10 phase, order of the source sublattices)
MAP = {"AL12MO": ("AL12M", (0, 1)), "AL4MO": ("AL4M", (0, 1)), "AL5MO": ("AL5M", (0, 1)), "AL3M_L": ("AL3TI_LT", (0, 1)), "ALM3_D019": ("ALTI3_D019", (1, 0)), "ALTI": ("ALTI_L10", (0, 1)),
       "DELTA_A15": ("ALM3_A15", (1, 0)), "SIGMA": ("SIGMA_D8B", (0, 1, 2)), "GAMMA_PRIME": ("AL6MOTI3", (0, 1, 2)), "BCC_B2": ("B2_BCC", (0, 1, 2)),
       "ETA_AL2TI": ("AL2TI", (0, 1)), "EPSILON": ("AL3M_D022", (0, 1)), "EPSILON_L": ("AL3TI_LT", (0, 1)), "ZETA_AL5TI2": ("AL5TI2", (0, 1)), "KAPPA": ("AL69TA39", (0, 1)),
       "PHI_ALTA": ("AL38TA48", (0, 1)), "GAMMA": ("ALTI_L10", (0, 1)), "O_ALTATI2": ("ALTATI2_O", (0, 1)), "TAU_B82": ("TI3TAAL2_B82", (0, 1, 2))}
if TAG == "11Wit":
    MAP["SIGMA"] = ("SIGMA_D8B", (1, 2, 0))
if TAG == "24Xia":
    MAP = {}                                                   # the source has the phase names of RHEA10 already
SITES = {"AL6MOTI3": (3, 1, 6), "ALTATI2_O": (.75, .25), "TI3TAAL2_B82": (3, 1, 2)}
SOLUTION = ("BCC_A2", "LIQUID", "HCP_A3", "FCC_A1")
src, old = Database(SRC), Database(OLD)
est = {(r["phase"], r["constituents"], int(r["order"])) for r in csv.DictReader(open(PROV)) if "estimate" in r["source"] or "DFT" in r["source"]}
S = {e: symengine.Symbol("GHSER" + e) for e in ("AL", "MO", "TA", "TI", "CR")}


def flat(db, e, keep=()):
    e = e.xreplace({symengine.Symbol("GFCCMO"): symengine.Symbol("GHSERMO") + 15200 + .63 * v.T, symengine.Symbol("GHCPMO"): symengine.Symbol("GHSERMO") + 11550})
    for _ in range(5):
        e = e.xreplace({symengine.Symbol(k): (x.args[0] if isinstance(x, symengine.Piecewise) else x) for k, x in db.symbols.items() if k not in keep})
    return e


KEEP = tuple(str(s) for s in S.values()) + ("GBCCTI", "GFCCTI")


def con(arr):
    return ":".join(",".join(sorted(s.name for s in c)) for c in arr)


def excess(e, sites, arr):
    """expression minus the elements of an endmember; None for interactions"""
    return symengine.expand(e - sum(n * S.get(c, 0) for n, c in zip(sites, arr)))


ours = {}
for r in old._parameters.all():
    if r["parameter_type"] in "GL":
        ours[r["phase_name"], con(r["constituent_array"]), r["parameter_order"]] = flat(old, r["parameter"].args[0], KEEP)
new, conflicts = {}, []
srcp = {}
for r in src._parameters.all():
    if r["parameter_type"] not in "GL":
        continue
    name, order = MAP.get(r["phase_name"], (r["phase_name"], None))
    if TAG == "24Xia" and name not in old.phases:
        continue
    ph = src.phases[r["phase_name"]]
    order = order or tuple(range(len(ph.sublattices)))
    arr = [tuple(sorted(s.name for s in r["constituent_array"][i])) for i in order]
    sites = [ph.sublattices[i] for i in order]
    target = SITES.get(name) or tuple(old.phases[name].sublattices)
    f = round(target[0] / sites[0])
    e = flat(src, r["parameter"].args[0], KEEP)
    if all(len(c) == 1 for c in arr) and name not in SOLUTION + ("B2_BCC",):
        els = [c[0] for c in arr]
        e = f * excess(e, sites, els) + sum(n * S.get(c, 0) for n, c in zip(target, els))
    else:
        e = f * e
    srcp[name, ":".join(",".join(c) for c in arr), r["parameter_order"]] = symengine.expand(e)


if TAG == "24Xia":                                            # orders that the paper leaves out are zero there, but they carry a part of the binary correction here
    for p, c in (("BCC_A2", "AL,CR,TA:VA"), ("LIQUID", "AL,CR,TA")):
        for o in range(3):
            srcp.setdefault((p, c, o), symengine.Integer(0))
if TAG == "18Wit":
    k = "AL3MO", "AL:MO", 0
    d3 = srcp[k] - ours[k]                                     # Al3Mo there minus here
    for p in ("AL3M_D022", "AL3TI_LT"):
        ours[p, "AL:MO", 0] = symengine.expand(srcp[p, "AL:MO", 0] - d3)
        est.discard((p, "AL:MO", 0))
HCP_ALTA = -111000 + 36.6 * v.T
ours["HCP_A3", "AL,TA:VA", 0] = HCP_ALTA


def val(k):
    return None if k in est else ours.get(k)


def num(e, T=1300.):
    return float(e.subs({v.T: T, **{s: 0 for s in S.values()}, symengine.Symbol("GBCCTI"): 3000, symengine.Symbol("GFCCTI"): 6000}))


b2 = []
for (p, c, o), e in sorted(srcp.items()):
    arr = [q.split(",") for q in c.split(":")]
    els = {x for q in arr for x in q} - {"VA"}
    here = val((p, c, o))
    if TAG == "24Xia" and (len(els) < 2):
        continue
    note = ""
    if p == "B2_BCC":
        if els != {"AL", "TI"} and num(e) != 0:
            b2.append((c, o, e))
        continue
    if here is not None:
        if TAG == "18Wit" and c == "AL:MO" and p in ("AL3M_D022", "AL3TI_LT"):
            new[p, c, o] = (here, "moved with the stable Al3Mo")
        elif abs(num(e) - num(here)) > 50:
            conflicts.append(f"{p} {c} {o}: source - RHEA10 = {num(e) - num(here):.0f} J at 1300 K")
        continue
    if p in SOLUTION:
        if len(els) < 3:
            conflicts.append(f"{p} {c} {o}: only in the source, {num(e):.0f}")
            continue
        va = ":VA" if ":VA" in c else ""
        if p == "FCC_A1":
            continue
        d = 0
        el = sorted(els)
        for i in range(3):
            for j in range(i + 1, 3):
                k = (p, f"{el[i]},{el[j]}{va}", 0)
                q = symengine.expand(srcp.get(k, 0) - (val(k) or 0))
                if q != 0 and abs(num(q)) > 50:
                    d += (4 if o in (i, j) else 1) * q
        if d != 0:
            e, note = symengine.expand(e + d), "4 or 1*(difference of the binary L0) added"
    elif sum(len(q) > 1 for q in arr) == 1 and max(len(q) for q in arr) == 2 and o == 0:
        d = 0
        i = next(i for i, q in enumerate(arr) if len(q) == 2)
        for m in arr[i]:
            k = (p, ":".join(m if j == i else q[0] for j, q in enumerate(arr)), 0)
            if val(k) is not None and k in srcp:
                d += srcp[k] - val(k)
        if d != 0 and abs(num(d)) > 50:
            e, note = symengine.expand(e + 2 * d), "2*(difference of the endmembers) added"
    if p == "AL3MO" and c == "MO:TI":
        continue                                               # Al sublattice of AL3MO holds only Al here
    if els <= {"AL", "MO"} and p in ("AL3MO", "ALM3_A15", "AL8MO3") or els <= {"AL", "TA"} and p in ("SIGMA_D8B", "AL69TA39", "AL38TA48") or \
            TAG == "24Xia" and els <= {"AL", "CR"} and p in ("AL3M_D022", "AL4CR", "AL8CR5_D810", "AL8CR5_D82") or els <= {"AL", "TI"} and p in ("AL2TI", "AL3TI_LT", "AL5TI2", "ALTI_L10", "ALTI3_D019"):
        conflicts.append(f"{p} {c} {o}: binary parameter only in the source, {num(e):.0f}")
        continue
    new[p, c, o] = (e, note)
fmt = lambda e: re.sub(r"(\d+\.\d{4,})(?!e)", lambda m: repr(round(float(m[1]), 9 if float(m[1]) < 1 else 4)), str(e)).replace("**", "^").replace("^", "**").replace("1.0*", "").replace(" ", "")
print(len(new), "parameters")
for k, (e, n) in sorted(new.items()):
    print("  ", *k, fmt(e), "|", n)
print("B2"), [print("  ", c, o, fmt(e)) for c, o, e in b2]
print("differences and omissions:"), [print("  ", q) for q in conflicts]
if len(sys.argv) > 5:
    P3, PB = os.path.join(HERE, "..", "al_ternary_parameters.csv"), os.path.join(HERE, "..", "b2_parameters.csv")
    if any(TAG in r["source"] for r in csv.DictReader(open(P3))):
        raise SystemExit("already there")
    with open(P3, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        for (p, c, o), (e, n) in sorted(new.items()):
            w.writerow([p, c, "L" if "," in c else "G", o, fmt(e), 1, TAG + (" + this work" if n else ""), "adopted", n])
    if TAG == "11Wit":                                         # the source has the same L(Al,Ta:X) for every X it contains (Al, Ta, Ti): a pure pair energy. It is kept so for the other metals.
        b2 += [(f"AL,TA:{m}:VA", 0, srcp["B2_BCC", "AL,TA:TI:VA", 0]) for m in ("CR", "HF", "MO", "NB", "V", "W", "ZR")]
    seen = set()
    with open(PB, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        for c, o, e in b2:
            a, b = c.split(":")[:2]
            if (frozenset((a, b)), o) not in seen:
                seen.add((frozenset((a, b)), o))
                w.writerow([f"{max(a, b, key=len)}:{min(a, b, key=len)}" if len(a) != len(b) else f"{a}:{b}", "L" if "," in a + b else "G", o, fmt(e), TAG, "adopted", "pair energy, as for the other X" if b in ("CR", "HF", "MO", "NB", "V", "W", "ZR") else "ternary" if len(set((a + "," + b).split(","))) > 2 else ""])
