"""Feasibility count: how many experimentally characterised alloys in the open
MPEA dataset (Borg et al., Sci. Data 7, 430, 2020; Apache-2.0) fall inside the
element sets an open RHEA CALPHAD database could cover, and how their phase
labels are distributed.

Usage: python count_mpea.py path/to/MPEA_dataset.csv  out_dir
"""
import csv, re, sys, collections as C
from pathlib import Path

S6 = {"Ti", "Zr", "Hf", "Nb", "Ta", "Mo"}
S9 = S6 | {"V", "W", "Cr"}
S9AL = S9 | {"Al"}
REFRACTORY = {"Ti","Zr","Hf","V","Nb","Ta","Cr","Mo","W","Re","Ru","Os","Rh","Ir"}
SETS = [("6 el (current DB)", S6), ("9 el (+V,W,Cr)", S9), ("9 el + Al", S9AL)]


def parse(formula):
    comp = {}
    for el, amt in re.findall(r"([A-Z][a-z]?)([0-9.]*)", formula.replace(" ", "")):
        comp[el] = comp.get(el, 0.0) + (float(amt) if amt else 1.0)
    tot = sum(comp.values())
    return {k: v / tot for k, v in comp.items() if v > 0}


def key(comp):
    return tuple(sorted((k, round(v, 3)) for k, v in comp.items()))


def label_class(m):
    """Collapse the dataset's microstructure strings into ML classes."""
    if not m:
        return None
    p = m.split("+")
    if p == ["BCC"]:
        return "single BCC"
    if "FCC" in p or "L12" in p:
        return "contains FCC/L12"
    if "B2" in p:
        return "BCC/B2 (ordered)"
    if "Laves" in p:
        return "BCC + Laves"
    if "HCP" in p:
        return "BCC + HCP"
    if p.count("BCC") >= 2 and set(p) <= {"BCC"}:
        return "BCC + BCC"
    if "Sec." in p:
        return "BCC + other IM"
    return "other"


def main(src, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    entries = {}   # (alloy, route, doi) -> label  (one per alloy/route/paper)
    for r in rows:
        comp = parse(r["FORMULA"])
        route = r["PROPERTY: Processing method"] or "UNKNOWN"
        m = r["PROPERTY: Microstructure"]
        k = (key(comp), route, r["REFERENCE: doi"].strip().lower())
        if k not in entries or (m and not entries[k][1]):
            entries[k] = (comp, m)

    lines = []
    w = lines.append
    w(f"Source rows: {len(rows)}; unique (alloy, route, paper) entries: {len(entries)}\n")

    routes = C.Counter(k[1] for k in entries)
    w("Entries by processing route: " + ", ".join(f"{a} {b}" for a, b in routes.most_common()) + "\n")

    per_route = {}
    detail = []
    for route in ["CAST", "ANNEAL"]:
        sub = [(k, c, m) for k, (c, m) in entries.items() if k[1] == route and m]
        alloys = {}
        for k, c, m in sub:
            alloys.setdefault(k[0], []).append((c, m, k[2]))
        per_route[route] = alloys
        refr = {a: v for a, v in alloys.items()
                if sum(x for el, x in a if el in REFRACTORY) >= 0.5}
        w(f"\n## {route}: labelled entries {len(sub)}, unique alloys {len(alloys)}, "
          f"refractory-based (>=50 at.% refractory) {len(refr)}\n")
        w("| element set | unique alloys | labelled entries | papers |")
        w("|---|---|---|---|")
        for name, S in SETS:
            inn = {a: v for a, v in alloys.items() if {el for el, _ in a} <= S}
            ent = sum(len(v) for v in inn.values())
            papers = len({d for v in inn.values() for *_, d in v})
            w(f"| {name} | {len(inn)} | {ent} | {papers} |")
            for a, v in inn.items():
                for c, m, d in v:
                    detail.append((route, name, "-".join(el for el, _ in a),
                                   " ".join(f"{el}{x:.3f}" for el, x in a), m,
                                   label_class(m), d))
        # class balance per set, counted per unique alloy (majority label; ties -> first)
        for name, S in SETS:
            inn = {a: v for a, v in alloys.items() if {el for el, _ in a} <= S}
            cls = C.Counter()
            conflicts = 0
            for a, v in inn.items():
                labs = C.Counter(label_class(m) for _, m, _ in v)
                if len(labs) > 1:
                    conflicts += 1
                cls[labs.most_common(1)[0][0]] += 1
            w(f"\n{route} / {name}: class balance per unique alloy "
              f"(alloys with conflicting labels across papers: {conflicts})")
            for c_, n in cls.most_common():
                w(f"  {c_:22s} {n:4d}  ({100*n/max(1,len(inn)):.0f}%)")
        # what keeps refractory alloys out of the 9+Al set
        outside = C.Counter()
        for a in refr:
            extra = {el for el, _ in a} - S9AL
            for el in extra:
                outside[el] += 1
        n_out = sum(1 for a in refr if {el for el, _ in a} - S9AL)
        w(f"\n{route}: refractory-based alloys outside 9+Al: {n_out}; elements responsible: "
          + ", ".join(f"{e} {n}" for e, n in outside.most_common(12)))
        # how often each element appears in the in-scope set
        inn9 = [a for a in alloys if {el for el, _ in a} <= S9AL]
        elc = C.Counter(el for a in inn9 for el, _ in a)
        w(f"{route}: element frequency within 9+Al alloys: "
          + ", ".join(f"{e} {n}" for e, n in elc.most_common()))
        ncomp = C.Counter(len(a) for a in inn9)
        w(f"{route}: number of components within 9+Al alloys: "
          + ", ".join(f"{k}:{ncomp[k]}" for k in sorted(ncomp)))
        systems = C.Counter("-".join(sorted(el for el, _ in a)) for a in inn9)
        w(f"{route}: distinct element systems within 9+Al: {len(systems)}; "
          f"largest: " + ", ".join(f"{s} {n}" for s, n in systems.most_common(8)))

    # overlap of cast and annealed (same alloy both ways)
    both = set(per_route["CAST"]) & set(per_route["ANNEAL"])
    both9 = [a for a in both if {el for el, _ in a} <= S9AL]
    w(f"\nAlloys with both CAST and ANNEAL labels: {len(both)} (within 9+Al: {len(both9)})")

    with open(out / "mpea_in_scope_entries.csv", "w", newline="") as f:
        cw = csv.writer(f)
        cw.writerow(["route", "smallest_set", "system", "composition_at_frac",
                     "microstructure", "class", "doi"])
        seen = set()
        for row in detail:   # keep each entry once, under its smallest set
            k = (row[0], row[3], row[4], row[6])
            if k in seen:
                continue
            seen.add(k); cw.writerow(row)
    (out / "mpea_counts.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
