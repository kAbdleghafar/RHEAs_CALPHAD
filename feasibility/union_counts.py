"""Union of unique compositions (rounded at.% to 0.1) across the three open sources.
Usage: python union_counts.py MPEA_dataset.csv Dataset_HEAs.xlsx database_of_HEAs.csv out_dir"""
import csv, sys, re, collections as C
from pathlib import Path
import openpyxl
sys.path.insert(0, str(Path(__file__).parent))
from count_other import parse, vlad_coarse, peivaste_coarse, S6, S9, S9AL
from count_mpea import label_class

def multi(lbl_class):
    return None if lbl_class is None else lbl_class != "single BCC"

def main(mpea, xlsx, vcsv, out):
    src = C.defaultdict(dict)   # comp -> {source: set(multi flags)}
    for r in csv.DictReader(open(mpea, encoding="utf-8-sig")):
        if r["PROPERTY: Processing method"] != "CAST" or not r["PROPERTY: Microstructure"]:
            continue
        k = parse(r["FORMULA"])
        if k: src[k].setdefault("MPEA-cast", set()).add(multi(label_class(r["PROPERTY: Microstructure"])))
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    for ws in wb.worksheets:
        for r in list(ws.iter_rows(values_only=True))[1:]:
            if r and r[0] and r[1]:
                k = parse(r[0])
                if k: src[k].setdefault("Peivaste", set()).add(peivaste_coarse(r[1]) != "single BCC")
    for r in csv.DictReader(open(vcsv)):
        if "exper" not in r["Experimental or theoretical"].lower(): continue
        det = (r["Experimental details"] + " " + r["Special conditions"]).lower()
        if re.search(r"anneal|homogeni|heat[- ]treat|aged|aging|sputter|milling|mechanical alloy|powder|sps|film|coating|hydrid", det): continue
        if not re.search(r"arc[- ]melt|cast|levitation|induction melt", det): continue
        k = parse(r["Alloy"])
        if k: src[k].setdefault("LLM-cast", set()).add(vlad_coarse(r["Phase"]) != "single BCC")
    L = ["| element set | curated (MPEA-cast or Peivaste) | of which any source says multiphase | + LLM-cast leads | of which multiphase |",
         "|---|---|---|---|---|"]
    for name, S in [("6 el", S6), ("9 el", S9), ("9 el + Al", S9AL)]:
        inn = {k: v for k, v in src.items() if {e for e, _ in k} <= S}
        cur = {k: v for k, v in inn.items() if "MPEA-cast" in v or "Peivaste" in v}
        cm = sum(1 for v in cur.values() if any(True in s for s in v.values() if s is not None))
        al = sum(1 for v in inn.values() if any(True in s for s in v.values()))
        L.append(f"| {name} | {len(cur)} | {cm} | {len(inn)} | {al} |")
    ov = C.Counter(tuple(sorted(v)) for k, v in src.items() if {e for e, _ in k} <= S9AL)
    L.append("\nSource overlap within 9+Al: " + "; ".join(f"{'+'.join(a)} {b}" for a, b in ov.most_common()))
    Path(out, "union_counts.md").write_text("\n".join(L) + "\n"); print("\n".join(L))

if __name__ == "__main__":
    main(*sys.argv[1:5])
