"""
Assemble an open Hf-Mo-Nb-Ta-Ti-Zr CALPHAD database (RHEA6-SGTE) from the
SGTE collection of binary datasets:

    B. Hallstedt, "The SGTE collection of binary datasets",
    Calphad 89 (2025) 102833, doi:10.1016/j.calphad.2025.102833  (CC BY 4.0)

One assessment is used per binary (SELECTION). The files are read with
pycalphad and merged:
  * symbols (unary functions etc.) must be identical wherever repeated;
  * phases must have the same sublattice site ratios and model hints;
    constituent lists are merged per sublattice (union);
  * parameters are keyed by (phase, constituent array, type, order); a repeated
    key must carry the same expression, otherwise the build stops.
  * C15_LAVES is modelled in Hf-Mo (Shao 2002) and Mo-Zr (Jerlerud Perez &
    Sundman 2003), both as (A,B)2(A,B)1. The merged phase (Hf,Mo,Zr)2(Hf,Mo,Zr)1
    needs the endmembers HF:ZR and ZR:HF, which no source gives (there is no
    Hf-Zr Laves phase). They are set to the site-weighted average of the HF:HF
    and ZR:ZR endmembers: no extra stability. This is an estimate.

No ternary or higher-order interaction parameters exist in the sources, so
multicomponent solution phases are Muggianu extrapolations of the binaries.

Usage:
    python build_tdb.py <dir with SGTE binary .tdb files> <output.tdb>
Writes <output.tdb> and <output>_provenance.csv.
"""
import os
import sys
import datetime
import warnings

import symengine
from pycalphad import Database, variables as v
from pycalphad.io.database import Phase
from pycalphad.variables import Species

warnings.filterwarnings("ignore")

# "-LB" = SGTE Landolt-Boernstein selection (one unary set, one set of phase
# names). Hf-Zr has no LB dataset; 02Bit is by the authors of the Hf-Ti LB set.
SELECTION = {
    "Hf-Mo": "HfMo-02Sha-LB",
    "Hf-Nb": "HfNb-96Fer-LB",
    "Hf-Ta": "HfTa-95Fer-LB",
    "Hf-Ti": "HfTi-97Bit-LB",
    "Hf-Zr": "HfZr-02Bit",
    "Mo-Nb": "MoNb-80Che-LB",
    "Mo-Ta": "MoTa-91Kau-LB",
    "Mo-Ti": "MoTi-98Sau-LB",
    "Mo-Zr": "MoZr-03Jer-LB",
    "Nb-Ta": "NbTa-04Xio-LB",
    "Nb-Ti": "NbTi-01Zha-LB",
    "Nb-Zr": "NbZr-91Fer-LB",
    "Ta-Ti": "TaTi-98Sau-LB",
    "Ta-Zr": "TaZr-95Fer-LB",
    "Ti-Zr": "TiZr-94Har-LB",
}


def header_reference(path):
    lines = [l.strip().lstrip("$").strip() for l in open(path, encoding="latin-1")
             if l.lstrip().startswith("$")]
    lines = [l for l in lines if l and not l.lower().startswith("database for")]
    out = []
    for l in lines:          # the reference is the first block of comment lines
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


def pkey(rec):
    return (rec["phase_name"], rec["constituent_array"], rec["parameter_type"],
            rec["parameter_order"], rec.get("diffusing_species"))


def fmt_key(k):
    phase, cons, ptype, order, _ = k
    c = ":".join(",".join(sorted(s.name for s in sub)) for sub in cons)
    return f"{ptype}({phase},{c};{order})"


def main(src_dir, out_path):
    merged = Database()
    params, source = {}, {}
    refs = {}
    for system, name in SELECTION.items():
        path = os.path.join(src_dir, name + ".tdb")
        db = Database(path)
        refs[system] = (name, header_reference(path))
        merged.elements |= db.elements
        merged.species |= db.species
        for sym, expr in db.symbols.items():
            if sym in merged.symbols and not same_expr(merged.symbols[sym], expr):
                raise SystemExit(f"symbol {sym} differs in {name}")
            merged.symbols.setdefault(sym, expr)
        for pname, ph in db.phases.items():
            if pname in merged.phases:
                old = merged.phases[pname]
                if tuple(old.sublattices) != tuple(ph.sublattices):
                    raise SystemExit(f"{pname}: site ratios differ in {name}")
                if old.model_hints != ph.model_hints:
                    raise SystemExit(f"{pname}: model hints differ in {name}")
                cons = tuple(a | b for a, b in zip(old.constituents, ph.constituents))
                old.constituents = cons
            else:
                new = Phase()
                new.name = ph.name
                new.constituents = tuple(ph.constituents)
                new.sublattices = tuple(ph.sublattices)
                new.model_hints = dict(ph.model_hints)
                merged.phases[pname] = new
        for rec in db._parameters.all():
            k = pkey(rec)
            if k in params:
                if not same_expr(params[k]["parameter"], rec["parameter"]):
                    raise SystemExit(f"parameter {fmt_key(k)} differs: {name} vs {source[k]}")
                continue
            params[k] = dict(rec)
            source[k] = name

    # ---- C15_LAVES cross endmembers (estimate)
    added = []
    lav = merged.phases.get("C15_LAVES")
    if lav is not None:
        sp = {s.name: s for s in merged.species}

        def key(a, b):
            return ("C15_LAVES", ((sp[a],), (sp[b],)), "G", 0, Species(None))

        g_hfhf = params[key("HF", "HF")]["parameter"]
        g_zrzr = params[key("ZR", "ZR")]["parameter"]
        for a, b in (("HF", "ZR"), ("ZR", "HF")):
            k = key(a, b)
            if k not in params:
                # each endmember is Piecewise((expr, T-range), (0, True))
                e_hf, cond = g_hfhf.args[0], g_hfhf.args[1]
                e_zr = g_zrzr.args[0]
                w = symengine.Rational(2, 3) if a == "HF" else symengine.Rational(1, 3)
                expr = symengine.Piecewise((symengine.expand(w * e_hf + (1 - w) * e_zr), cond),
                                           (0, True))
                params[k] = {"phase_name": "C15_LAVES", "constituent_array": k[1],
                             "parameter_type": "G", "parameter_order": 0,
                             "parameter": expr, "diffusing_species": Species(None),
                             "reference": "EST"}
                source[k] = "estimate (this work)"
                added.append(fmt_key(k))

    for rec in params.values():
        merged._parameters.insert(rec)

    tmp = out_path + ".tmp"
    merged.to_file(tmp, fmt="tdb", if_exists="overwrite")
    body = open(tmp).read()
    os.remove(tmp)

    hdr = [
        "$ ======================================================================",
        "$  RHEA6-SGTE: open CALPHAD database for Hf-Mo-Nb-Ta-Ti-Zr",
        f"$  Built {datetime.date.today().isoformat()} by build_tdb.py from",
        "$    B. Hallstedt, The SGTE collection of binary datasets,",
        "$    Calphad 89 (2025) 102833, doi:10.1016/j.calphad.2025.102833",
        "$  Licence: CC BY 4.0 (as the source). Cite Hallstedt (2025) and",
        "$  every binary assessment listed below.",
        "$",
        "$  Changes made in merging (statement of changes, CC BY 4.0):",
        "$   * the 15 binary datasets below are combined; constituent lists of",
        "$     shared phases are merged; shared unary functions and parameters",
        "$     were checked to be identical in every source file",
        "$   * C15_LAVES becomes (HF,MO,ZR)2(HF,MO,ZR)1; the endmembers",
        "$     " + ", ".join(added),
        "$     are ESTIMATED as site-weighted averages of HF:HF and ZR:ZR",
        "$   * no ternary or higher-order parameters: multicomponent solution",
        "$     phases are Muggianu extrapolations of the binaries",
        "$   * Laves phases dissolve only Hf, Mo and Zr",
        "$",
        "$  Binary assessments used:",
    ]
    for system, (name, ref) in refs.items():
        hdr.append(f"$   {system:6s} {name:14s} {ref}")
    hdr.append("$ ======================================================================")
    with open(out_path, "w") as f:
        f.write("\n".join(hdr) + "\n" + body)

    prov = os.path.splitext(out_path)[0] + "_provenance.csv"
    with open(prov, "w") as f:
        f.write("parameter,source_dataset\n")
        for k in params:
            f.write(f"\"{fmt_key(k)}\",{source[k]}\n")
    print(f"wrote {out_path}: {len(merged.symbols)} symbols, {len(merged.phases)} phases, "
          f"{len(params)} parameters; estimated: {added}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
