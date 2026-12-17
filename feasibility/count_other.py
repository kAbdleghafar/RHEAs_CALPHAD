"""Coverage counts for two further open HEA phase compilations:
 - Peivaste et al., Sci. Rep. 13, 22556 (2023), CC BY 4.0: Dataset_HEAs.xlsx, all sheets merged
 - Vladimirchizh/hea_database (CC BY 4.0), LLM-extracted from papers (low trust)
Usage: python count_other.py Dataset_HEAs.xlsx database_of_HEAs.csv out_dir
"""
import csv, re, sys, collections as C
from pathlib import Path
import openpyxl

ELEMS = set("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi".split())
S6 = {"Ti", "Zr", "Hf", "Nb", "Ta", "Mo"}; S9 = S6 | {"V", "W", "Cr"}; S9AL = S9 | {"Al"}
SETS = [("6 el", S6), ("9 el", S9), ("9 el + Al", S9AL)]


def parse(f):
    s = str(f).replace(" ", "").replace("(", "").replace(")", "")
    toks = re.findall(r"([A-Z][a-z]?)([0-9]*\.?[0-9]*)", s)
    if not toks or "".join(a + b for a, b in toks) != s:
        return None
    comp = {}
    for el, amt in toks:
        if el not in ELEMS:
            return None
        comp[el] = comp.get(el, 0) + (float(amt) if amt not in ("", ".") else 1.0)
    t = sum(comp.values())
    if t <= 0:
        return None
    return tuple(sorted((k, round(v / t, 3)) for k, v in comp.items() if v > 0))


def report(name, recs, coarse, out_lines):
    """recs: list of (compkey, label, extra)."""
    w = out_lines.append
    alloys = C.defaultdict(list)
    for k, lab, ex in recs:
        alloys[k].append((lab, ex))
    w(f"\n## {name}: records {len(recs)}, unique compositions {len(alloys)}\n")
    w("| element set | unique alloys | records | alloys with conflicting labels |")
    w("|---|---|---|---|")
    for sn, S in SETS:
        inn = {a: v for a, v in alloys.items() if {e for e, _ in a} <= S}
        conf = sum(1 for v in inn.values() if len({coarse(l) for l, _ in v}) > 1)
        w(f"| {sn} | {len(inn)} | {sum(len(v) for v in inn.values())} | {conf} |")
    for sn, S in SETS:
        inn = {a: v for a, v in alloys.items() if {e for e, _ in a} <= S}
        cls = C.Counter(C.Counter(coarse(l) for l, _ in v).most_common(1)[0][0] for v in inn.values())
        w(f"\n{name} / {sn}: class balance per unique alloy")
        for c_, n in cls.most_common(10):
            w(f"  {c_:28s} {n:4d} ({100*n/max(1,len(inn)):.0f}%)")
    inn = [a for a in alloys if {e for e, _ in a} <= S9AL]
    w(f"{name}: distinct element systems within 9+Al: "
      f"{len({tuple(e for e,_ in a) for a in inn})}")
    return alloys


def peivaste_coarse(l):
    l = str(l).strip().upper().replace(" ", "")
    return {"BCC": "single BCC"}.get(l, l)


def vlad_coarse(l):
    s = str(l).upper()
    parts = [p.strip() for p in s.split("+")]
    if len(parts) == 1 and re.fullmatch(r"(SINGLE[- ]?PHASE )?(DISORDERED )?BCC( SOLID SOLUTION)?( \(A2\))?|A2", parts[0]):
        return "single BCC"
    if "AMORPH" in s: return "amorphous"
    if "FCC" in s or "L12" in s: return "contains FCC/L12"
    if "LAVES" in s or "C15" in s or "C14" in s or "C36" in s: return "BCC + Laves"
    if "B2" in s: return "contains B2"
    if "HCP" in s or "Α" in s or "ALPHA" in s: return "contains HCP"
    if s.count("BCC") >= 2: return "BCC + BCC"
    if "BCC" in s: return "BCC + other"
    return "other"


def main(xlsx, vcsv, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    L = []
    # --- Peivaste
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    recs, bad = [], 0
    for ws in wb.worksheets:
        for r in list(ws.iter_rows(values_only=True))[1:]:
            if not r or r[0] is None or r[1] is None:
                continue
            k = parse(r[0])
            if k is None:
                bad += 1; continue
            recs.append((k, str(r[1]).strip(), ws.title))
    L.append(f"Peivaste: unparseable formulas skipped: {bad}")
    labs = C.Counter(peivaste_coarse(l) for _, l, _ in recs)
    L.append("Peivaste label vocabulary: " + ", ".join(f"{a} {b}" for a, b in labs.most_common(15)))
    pa = report("Peivaste 2023 (all sheets merged)", recs, peivaste_coarse, L)

    # --- Vladimirchizh (LLM-extracted)
    vrecs, vbad, ann = [], 0, 0
    for r in csv.DictReader(open(vcsv, encoding="utf-8")):
        if "exper" not in r["Experimental or theoretical"].lower():
            continue
        k = parse(r["Alloy"])
        if k is None:
            vbad += 1; continue
        det = (r["Experimental details"] + " " + r["Special conditions"]).lower()
        route = "anneal/HT" if re.search(r"anneal|homogeni|heat[- ]treat|aged|aging", det) else \
                ("cast" if re.search(r"arc[- ]melt|cast|levitation|induction melt", det) else "other")
        vrecs.append((k, r["Phase"], route))
    L.append(f"\nVladimirchizh: experimental records with parseable formula {len(vrecs)} (skipped {vbad})")
    L.append("route keywords: " + ", ".join(f"{a} {b}" for a, b in C.Counter(x[2] for x in vrecs).most_common()))
    va = report("Vladimirchizh hea_database (LLM-extracted, all routes)", vrecs, vlad_coarse, L)
    vcast = [x for x in vrecs if x[2] == "cast"]
    report("Vladimirchizh, melt/cast with no heat-treatment keyword", vcast, vlad_coarse, L)

    # union of unique compositions across sources (with MPEA cast set if given)
    union = {a for a in list(pa) + list(va) if {e for e, _ in a} <= S9AL}
    L.append(f"\nUnion Peivaste + Vladimirchizh, unique compositions within 9+Al: {len(union)}; "
             f"within 9 el: {sum(1 for a in union if {e for e,_ in a} <= S9)}; "
             f"within 6 el: {sum(1 for a in union if {e for e,_ in a} <= S6)}")
    with open(out / "union_in_scope_compositions.csv", "w", newline="") as f:
        cw = csv.writer(f); cw.writerow(["composition", "source", "label", "extra"])
        for src, al in [("peivaste", pa), ("vladimirchizh", va)]:
            for a, v in al.items():
                if {e for e, _ in a} <= S9AL:
                    for lab, ex in v:
                        cw.writerow([" ".join(f"{e}{x}" for e, x in a), src, lab, ex])
    (out / "other_counts.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*sys.argv[1:4])
