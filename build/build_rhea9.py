"""
Assemble RHEA9-SGTE, an open CALPHAD database for
Cr-Hf-Mo-Nb-Ta-Ti-V-W-Zr, from the SGTE collection of binary datasets:

    B. Hallstedt, "The SGTE collection of binary datasets",
    Calphad 89 (2025) 102833, doi:10.1016/j.calphad.2025.102833  (CC BY 4.0)

One assessment per binary (SELECTION, 36 binaries). Rules:
  * Landolt-Boernstein ("-LB") datasets are preferred: they share one set of
    unary functions, phase names and one Laves-phase convention,
        G(LAVES,i:i) = 3*GHSER_i + 15000 J/mol of formula units.
  * Three binaries are first brought onto that convention by
    harmonise_laves.py (Cr-Hf and Cr-Ti: refitted antisite terms; W-Zr:
    stoichiometric W2ZR_C15 folded into C15_LAVES). Their harmonised files are
    used here.
  * Mo-Ti is not taken as published: timo_refit/MoTi-26fit.tdb is Saunders
    1998 (MoTi-98Sau-LB) with the bcc, liquid and hcp interactions refitted to
    DFT and the consensus of eight assessments (see timo_refit/README.md).
  * Mo-Ta likewise: mota_refit/MoTa-26fit.tdb is Kaufman 1991 (MoTa-91Kau-LB)
    with the bcc and liquid interactions refitted (see mota_refit/README.md).
  * Mo-V likewise: mov_check/MoV-26fit.tdb is Yang et al. 2021 (MoV-21Yan) with
    the bcc and liquid interactions refitted (see mov_check/README.md).
  * V-W likewise: vw_check/VW-26fit.tdb is Bratberg 2005 (VW-05Bra-LB) with all
    interactions refitted (see vw_check/README.md).
  * Ti-W is tiw_check/TiW-25Spi.tdb: Spitaler & Romaner 2025 transcribed onto the
    SGTE unaries (not in the SGTE collection; see tiw_check/README.md).
  * Symbols must be identical wherever repeated. Phases must have the same
    site ratios and model hints; constituents are merged (union).
  * A parameter given by several sources must have the same expression. If
    the expressions differ only in their temperature limits, the widest range
    is kept (recorded in the header).
  * Phases dropped: A2_BCC and B2_BCC of Ta-W (B2 ordering is not part of the
    LB selection).
  * Every Laves phase gets all endmembers i:j of its constituents. Missing
    ones are ESTIMATED by the convention: G(i:i) = 3*GHSER_i + 15000 and
    G(i:j) = 2*GHSER_i + GHSER_j + 15000 (site-weighted average of the pure
    endmembers, zero reciprocal energy): no extra stability.

Ternary parameters are read from build/ternary/ternary_parameters.csv (rows
with status "adopted"); all other ternaries are Muggianu extrapolations of
the binaries.

Usage:
    python build_rhea9.py <SGTE dataset dir> <harmonised dir> <output.tdb>
Writes <output.tdb> and <output>_provenance.csv.
"""
import datetime
import os
import sys
import warnings

import symengine
from pycalphad import Database, variables as v
from pycalphad.io.database import Phase
from pycalphad.variables import Species

warnings.filterwarnings("ignore")

ELEMENTS = ["CR", "HF", "MO", "NB", "TA", "TI", "V", "W", "ZR"]

# system: (directory key, dataset name)
SELECTION = {
    # the 15 binaries of RHEA6-SGTE (Hf-Nb, Mo-Ta and Mo-Ti replaced)
    "Hf-Mo": ("sgte", "HfMo-02Sha-LB"),
    "Hf-Nb": ("sgte", "HfNb-02Gho"),        # Ghosh et al. 2002 (build/hfnbtatizr_split/): HfNb-96Fer-LB puts hcp
                                            # in Nb-27Hf below 1390 K, where single bcc is measured down to 1073 K
    "Hf-Ta": ("sgte", "HfTa-95Fer-LB"),
    "Hf-Ti": ("sgte", "HfTi-97Bit-LB"),
    "Hf-Zr": ("sgte", "HfZr-02Bit"),
    "Mo-Nb": ("sgte", "MoNb-80Che-LB"),
    "Mo-Ta": ("refit_mota", "MoTa-26fit"),  # Kaufman 1991 (LB) with bcc and liquid refitted
                                            # to DFT, the 1200 K thermochemistry and the
                                            # consensus lens (build/mota_refit/); Kaufman's bcc
                                            # is too weak (-4.75 kJ/mol at x=0.5), Turchi 2005's
                                            # too strong at high T (-18)
    "Mo-Ti": ("refit", "MoTi-26fit"),       # Saunders 1998 refitted to DFT and the consensus
                                            # phase diagram (build/timo_refit/); the LB set's bcc
                                            # is about 8 kJ/mol too repulsive at x = 0.5
    "Mo-Zr": ("sgte", "MoZr-03Jer-LB"),
    "Nb-Ta": ("sgte", "NbTa-04Xio-LB"),
    "Nb-Ti": ("sgte", "NbTi-01Zha-LB"),
    "Nb-Zr": ("sgte", "NbZr-91Fer-LB"),
    "Ta-Ti": ("sgte", "TaTi-98Sau-LB"),
    "Ta-Zr": ("sgte", "TaZr-95Fer-LB"),
    "Ti-Zr": ("sgte", "TiZr-94Har-LB"),
    # Cr
    "Cr-Hf": ("harm", "CrHf-10Pav-LBconv"),   # no LB dataset; harmonised
    "Cr-Mo": ("sgte", "CrMo-88Fri-LB"),
    "Cr-Nb": ("sgte", "CrNb-93Cos-LB"),
    "Cr-Ta": ("sgte", "CrTa-93Dup-LB"),
    "Cr-Ti": ("harm", "CrTi-24Flo-LBconv"),   # Flores 2024 (C14, C15, C36), harmonised; replaces
                                            # Saunders 1998 (no C36, Cr2Ti enthalpy -0.6 vs PBE -11
                                            # kJ/mol-atom; build/crti_check/)
    "Cr-V": ("sgte", "CrV-92Lee-LB"),
    "Cr-W": ("sgte", "CrW-88Gus-LB"),
    "Cr-Zr": ("sgte", "CrZr-98Zen-LB"),
    # V
    "Hf-V": ("sgte", "HfV-05Ser"),          # only dataset; LB convention
    "Mo-V": ("refit_mov", "MoV-26fit"),     # Yang et al. 2021 with bcc and liquid refitted to DFT and the
                                            # measured solidus/liquidus, without its doubtful bcc gap
                                            # (build/mov_check/)
    "Nb-V": ("sgte", "NbV-94Har-LB"),
    "Ta-V": ("sgte", "TaV-04Dan-LB"),
    "Ti-V": ("sgte", "TiV-02Gho-LB"),
    "V-W": ("refit_vw", "VW-26fit"),        # Bratberg 2005 (LB) refitted to DFT and the solidus of Rudy 1969; its
                                            # bcc enthalpy had the wrong sign (build/vw_check/)
    "V-Zr": ("vzr", "VZr-16Cui"),           # Cui et al. 2016 (build/vzr_ternary/): fits the measured
                                            # eutectoid (1070 K; VZr-05Ser: 1046 K), and the Nb-V-Zr
                                            # Laves description below is built on it
    # W
    "Hf-W": ("sgte", "HfW-02Sha-LB"),
    "Mo-W": ("sgte", "MoW-88Gus-LB"),
    "Nb-W": ("sgte", "NbW-97Hua-LB"),
    "Ta-W": ("sgte", "TaW-01Kau-LB"),
    "Ti-W": ("tiw", "TiW-25Spi"),           # Spitaler & Romaner 2025 (build/tiw_check/): agrees with DFT and with the
                                            # measured bcc gap and eutectoid; replaces TiW-96Jon-LB
    "W-Zr": ("harm", "WZr-05Che-LB-C15"),   # harmonised
}
# Excess (J/mol of formula units, over 2*GHSER_i + GHSER_j) of an estimated
# cross endmember i:j of a Laves phase that the i-j binary does not have.
# The plain convention (+15000) is not enough: in binaries with a BCC or HCP
# miscibility gap such a Laves phase becomes stable (Hf-Nb, Hf-Ta, Nb-Zr,
# Ta-Zr, Cr-W, Ti-W). With +30000 Ta-Zr, Cr-W and Ti-W still fail; +45000
# reproduces all 36 binaries (validation/check_binaries9.py). +60000 is used,
# leaving a margin for multicomponent alloys, where a Laves phase gains more
# configurational entropy than in a binary.
EST_CROSS = int(os.environ.get("RHEA9_EST_CROSS", 60000))
DROP_PHASES = {"TaW-01Kau-LB": {"A2_BCC", "B2_BCC"}, "MoTa-05Tur": {"A2_BCC", "B2_BCC"}}
# Ternary and higher-order parameters (see build/ternary/README.md). Set
# RHEA9_NO_TERNARY=1 to build the binary-only database.
REFIT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "timo_refit")
REFIT_DIRS = {"refit": REFIT_DIR,
              "refit_mota": os.path.join(os.path.dirname(os.path.abspath(__file__)), "mota_refit"),
              "refit_mov": os.path.join(os.path.dirname(os.path.abspath(__file__)), "mov_check"),
              "refit_vw": os.path.join(os.path.dirname(os.path.abspath(__file__)), "vw_check"),
              "vzr": os.path.join(os.path.dirname(os.path.abspath(__file__)), "vzr_ternary"),
              "tiw": os.path.join(os.path.dirname(os.path.abspath(__file__)), "tiw_check")}
REFIT_NOTE = {"MoTi-26fit": ("build/timo_refit/", "bcc, liquid and hcp interactions", "DFT and the consensus phase diagram"),
              "MoTa-26fit": ("build/mota_refit/", "bcc and liquid interactions",
                             "DFT, the bcc excess Gibbs energy at 1200 K and the consensus liquidus/solidus"),
              "MoV-26fit": ("build/mov_check/", "bcc and liquid interactions", "DFT and the measured solidus and liquidus (Rudy 1969)"),
              "VW-26fit": ("build/vw_check/", "bcc, liquid, fcc and hcp interactions", "DFT and the measured solidus (Rudy 1969)")}
TERNARY_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ternary", "ternary_parameters.csv")
ORIGINAL = {"CrHf-10Pav-LBconv": "CrHf-10Pav", "CrTi-24Flo-LBconv": "CrTi-24Flo", "WZr-05Che-LB-C15": "WZr-05Che-LB", "MoTi-26fit": "MoTi-98Sau-LB",
            "MoTa-26fit": "MoTa-91Kau-LB", "MoV-26fit": "MoV-21Yan", "VW-26fit": "VW-05Bra-LB"}
# Laves parameters from ternary systems: extra constituents, endmembers (value = excess over 2*GHSER_i + GHSER_j,
# replacing the estimate) and interactions
LAVES_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ternary", "laves_parameters.csv")


def ghser(el):
    return symengine.Symbol("GHSER" + (el if len(el) == 2 else el + el))


def header_reference(path):
    lines = [l.strip().lstrip("$").strip() for l in open(path, encoding="latin-1")
             if l.lstrip().startswith("$")]
    lines = [l for l in lines if l and not l.lower().startswith("database for")]
    out = []
    for l in lines:
        if l.startswith("=") or l.lower().startswith(("changes", "note")):
            break
        out.append(l)
        if len(" ".join(out)) > 160:
            break
    return " ".join(out)


def same_expr(a, b):
    try:
        return a == b or symengine.expand(a - b) == 0
    except Exception:
        return False


def branches(expr):
    """[(expr, (lo, hi)), ...] for a Piecewise of temperature ranges, or None.
    pycalphad stores conditions as relationals "lo <= T" and "T < hi"."""
    if not isinstance(expr, symengine.Piecewise):
        return None
    out = []
    a = expr.args
    for e, c in zip(a[0::2], a[1::2]):
        if c == symengine.true:
            continue
        lo = hi = None
        for rel in (c.args if isinstance(c, symengine.And) else [c]):
            if len(rel.args) != 2:
                return None
            x, y = rel.args
            if x.is_Number and not y.is_Number:
                lo = float(x)
            elif y.is_Number and not x.is_Number:
                hi = float(y)
            else:
                return None
        out.append((e, (lo, hi)))
    return out


def same_but_range(a, b):
    """True if a and b are Piecewise with the same branch expressions in the same
    order, differing only in temperature limits."""
    ba, bb = branches(a), branches(b)
    if not ba or not bb or len(ba) != len(bb):
        return False
    return all(same_expr(x[0], y[0]) for x, y in zip(ba, bb))


def span(expr):
    b = branches(expr)
    return (b[0][1][0] or 0.0, b[-1][1][1] or 1e9) if b else (0.0, 0.0)


def pkey(rec):
    return (rec["phase_name"], rec["constituent_array"], rec["parameter_type"],
            rec["parameter_order"], rec.get("diffusing_species"))


def fmt_key(k):
    phase, cons, ptype, order, _ = k
    c = ":".join(",".join(sorted(s.name for s in sub)) for sub in cons)
    return f"{ptype}({phase},{c};{order})"


def main(sgte_dir, harm_dir, out_path):
    dirs = {"sgte": sgte_dir, "harm": harm_dir, **REFIT_DIRS}
    merged = Database()
    params, source = {}, {}
    refs, range_notes = {}, []
    for system, (dkey, name) in SELECTION.items():
        path = os.path.join(dirs[dkey], name + ".tdb")
        db = Database(path)
        drop = DROP_PHASES.get(name, set())
        refpath = path if dkey in ("vzr", "tiw") else os.path.join(sgte_dir, ORIGINAL.get(name, name) + ".tdb")
        refs[system] = (name, header_reference(refpath))
        if dkey.startswith("refit"):
            where, what, to = REFIT_NOTE[name]
            refs[system] = (name, f"this work ({where}): {what} of "
                                  + ORIGINAL[name] + f" refitted to {to}; "
                                  + header_reference(refpath))
        merged.elements |= db.elements
        merged.species |= db.species
        for sym, expr in db.symbols.items():
            if sym in merged.symbols and not same_expr(merged.symbols[sym], expr):
                if same_but_range(merged.symbols[sym], expr):
                    if span(expr)[1] - span(expr)[0] > span(merged.symbols[sym])[1] - span(merged.symbols[sym])[0]:
                        merged.symbols[sym] = expr
                    range_notes.append(f"symbol {sym} ({name})")
                    continue
                raise SystemExit(f"symbol {sym} differs in {name}")
            merged.symbols.setdefault(sym, expr)
        for pname, ph in db.phases.items():
            if pname in drop:
                continue
            if pname in merged.phases:
                old = merged.phases[pname]
                if tuple(old.sublattices) != tuple(ph.sublattices):
                    raise SystemExit(f"{pname}: site ratios differ in {name}")
                if old.model_hints != ph.model_hints:
                    raise SystemExit(f"{pname}: model hints differ in {name}")
                old.constituents = tuple(a | b for a, b in zip(old.constituents, ph.constituents))
            else:
                new = Phase()
                new.name = ph.name
                new.constituents = tuple(ph.constituents)
                new.sublattices = tuple(ph.sublattices)
                new.model_hints = dict(ph.model_hints)
                merged.phases[pname] = new
        for rec in db._parameters.all():
            if rec["phase_name"] in drop:
                continue
            k = pkey(rec)
            if k in params:
                if same_expr(params[k]["parameter"], rec["parameter"]):
                    continue
                if same_but_range(params[k]["parameter"], rec["parameter"]):
                    a, b = span(params[k]["parameter"]), span(rec["parameter"])
                    if b[1] - b[0] > a[1] - a[0]:
                        params[k] = dict(rec)
                    range_notes.append(f"{fmt_key(k)}: {source[k]} / {name}")
                    continue
                raise SystemExit(f"parameter {fmt_key(k)} differs: {name} vs {source[k]}")
            params[k] = dict(rec)
            source[k] = name

    # ---- Laves phases: complete set of endmembers (estimates by convention)
    sp = {s.name: s for s in merged.species}
    rng = symengine.And(v.T >= 298.15, v.T < 6000)
    laves_rows = []
    if not os.environ.get("RHEA9_NO_TERNARY") and os.path.exists(LAVES_CSV):
        import csv
        for row in csv.DictReader(open(LAVES_CSV)):
            if row["status"].strip() != "adopted":
                continue
            ph = merged.phases[row["phase"]]
            arr = tuple(tuple(sp[e] for e in sorted(s.split(","))) for s in row["constituents"].split(":"))
            ph.constituents = tuple(a | frozenset(b) for a, b in zip(ph.constituents, arr))
            expr = symengine.sympify(row["value"]).xreplace({symengine.Symbol("T"): v.T})
            if row["type"] == "G":
                expr += 2 * ghser(arr[0][0].name) + ghser(arr[1][0].name)
            k = (row["phase"], arr, row["type"], int(row["order"]), Species(None))
            if k in params:
                raise SystemExit(f"Laves parameter {fmt_key(k)} already present")
            params[k] = {"phase_name": row["phase"], "constituent_array": arr, "parameter_type": row["type"],
                         "parameter_order": int(row["order"]), "parameter": symengine.Piecewise((expr, rng), (0, True)),
                         "diffusing_species": Species(None), "reference": row["source"].strip()}
            source[k] = row["source"].strip()
            laves_rows.append(f"{fmt_key(k)}  [{source[k]}]")
    estimated = {}
    for pname, ph in merged.phases.items():
        if "LAVES" not in pname:
            continue
        els = sorted({s.name for sub in ph.constituents for s in sub} - {"VA"})
        ph.constituents = tuple(frozenset(sp[e] for e in els) for _ in ph.constituents)
        n = 0
        for i in els:
            for j in els:
                k = (pname, ((sp[i],), (sp[j],)), "G", 0, Species(None))
                if k in params:
                    continue
                expr = (3 * ghser(i) + 15000 if i == j
                        else 2 * ghser(i) + ghser(j) + EST_CROSS)
                params[k] = {"phase_name": pname, "constituent_array": k[1],
                             "parameter_type": "G", "parameter_order": 0,
                             "parameter": symengine.Piecewise((expr, rng), (0, True)),
                             "diffusing_species": Species(None), "reference": "EST"}
                source[k] = "estimate (convention)"
                n += 1
        estimated[pname] = (els, n)

    # ---- ternary layer
    tern_rows = []
    if not os.environ.get("RHEA9_NO_TERNARY") and os.path.exists(TERNARY_CSV):
        import csv
        Tsym = symengine.Symbol("T")
        for row in csv.DictReader(open(TERNARY_CSV)):
            if row.get("status", "adopted").strip() != "adopted":
                continue
            ph = row["phase"].strip()
            els = sorted(e.strip().upper() for e in row["elements"].split(","))
            subs = merged.phases[ph].constituents
            arr = (tuple(sp[e] for e in els),) + tuple((sp["VA"],) for _ in subs[1:])
            expr = symengine.sympify(row["value"]).xreplace({Tsym: v.T})
            k = (ph, arr, "L", int(row["order"]), Species(None))
            if k in params:
                raise SystemExit(f"ternary parameter {fmt_key(k)} already present")
            params[k] = {"phase_name": ph, "constituent_array": arr, "parameter_type": "L",
                         "parameter_order": int(row["order"]),
                         "parameter": symengine.Piecewise((expr, rng), (0, True)),
                         "diffusing_species": Species(None), "reference": row["source"].strip()}
            source[k] = row["source"].strip()
            tern_rows.append(f"{fmt_key(k)} = {row['value']}  [{row['source'].strip()}]")

    for rec in params.values():
        merged._parameters.insert(rec)

    tmp = out_path + ".tmp"
    merged.to_file(tmp, fmt="tdb", if_exists="overwrite")
    body = open(tmp).read()
    os.remove(tmp)

    hdr = [
        "$ ======================================================================",
        "$  RHEA9-SGTE: open CALPHAD database for Cr-Hf-Mo-Nb-Ta-Ti-V-W-Zr",
        f"$  Built {datetime.date.today().isoformat()} by build_rhea9.py from",
        "$    B. Hallstedt, The SGTE collection of binary datasets,",
        "$    Calphad 89 (2025) 102833, doi:10.1016/j.calphad.2025.102833",
        "$  Licence: CC BY 4.0 (as the source). Cite Hallstedt (2025) and",
        "$  every binary assessment listed below.",
        "$",
        "$  Changes made in merging (statement of changes, CC BY 4.0):",
        "$   * the 36 binary datasets below are combined; constituent lists of",
        "$     shared phases are merged; shared unary functions and parameters",
        "$     were checked to be identical in every source file",
        "$   * Cr-Hf (Pavlu 2010): Laves pure and antisite endmembers replaced by",
        "$     the LB convention, antisite interactions refitted to the source",
        "$     (see build/harmonised/HARMONISATION.txt)",
        "$   * Cr-Ti (Flores 2024): the same for C14, C15 and C36",
        "$   * W-Zr (Chevalier 2005): stoichiometric W2ZR_C15 folded into",
        "$     C15_LAVES with conventional endmembers and fitted antisite terms",
        "$   * Ta-W: phases A2_BCC and B2_BCC (B2 ordering) not included",
        "$   * parameters given by two sources with different temperature limits",
        "$     only: the widest range is kept (" + str(len(range_notes)) + " cases)",
    ]
    for pname, (els, n) in estimated.items():
        hdr.append(f"$   * {pname} = ({','.join(els)})2({','.join(els)})1;")
        hdr.append(f"$     {n} endmembers ESTIMATED: i:i = 3*GHSER_i+15000,")
        hdr.append(f"$     i:j = 2*GHSER_i+GHSER_j+{EST_CROSS} (pair has no such Laves phase)")
    hdr += [
        "$   * ternary parameters: " + (str(len(tern_rows)) + " (build/ternary/)" if tern_rows else "none"),
    ] + [f"$       {t}" for t in tern_rows] + [
        f"$   * Laves parameters from ternary systems: {len(laves_rows)} (build/ternary/laves_parameters.csv)",
        "$     all other ternaries: Muggianu extrapolation of the binaries",
        "$",
        "$  Binary assessments used:",
    ]
    for system, (name, ref) in refs.items():
        hdr.append(f"$   {system:6s} {name:18s} {ref}")
    hdr.append("$ ======================================================================")
    with open(out_path, "w") as f:
        f.write("\n".join(hdr) + "\n" + body)

    prov = os.path.splitext(out_path)[0] + "_provenance.csv"
    with open(prov, "w") as f:
        f.write("parameter,source_dataset\n")
        for k in params:
            f.write(f"\"{fmt_key(k)}\",{source[k]}\n")
    print(f"wrote {out_path}: {len(merged.elements) - 1} elements, {len(merged.symbols)} symbols, "
          f"{len(merged.phases)} phases, {len(params)} parameters")
    for pname, (els, n) in estimated.items():
        print(f"  {pname}: {len(els)} constituents, {n} endmembers estimated")
    print(f"  range-only differences resolved: {len(range_notes)}")
    print(f"  ternary parameters: {len(tern_rows)}; Laves parameters from ternaries: {len(laves_rows)}")
    for t in tern_rows:
        print("    " + t)
    for r in range_notes:
        print("    " + r)


if __name__ == "__main__":
    main(*sys.argv[1:4])
