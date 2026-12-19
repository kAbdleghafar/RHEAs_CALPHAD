"""
Cross-check the as-cast labels of the 62 validation alloys (../mpea_ascast_9el.csv) against
the other open compilations.

    python crosscheck.py OUT_DIR

Per observation (one row per alloy and paper, from the MPEA dataset): ../../feasibility/out/
mpea_in_scope_entries.csv (route CAST). Other sources, matched on the composition rounded to
0.001: ../../feasibility/out/union_in_scope_compositions.csv (Peivaste 2023, curated but no
processing route; Vladimirchizh, LLM-extracted, leads only).
Writes OUT_DIR/entries.csv (one row per MPEA observation) and OUT_DIR/flags.csv (alloys whose
sources disagree on single BCC vs multiphase).
"""
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
FEAS = os.path.join(HERE, "..", "..", "feasibility", "out")


def key(s):
    s = str(s).replace(" ", "")
    toks = re.findall(r"([A-Z][a-z]?)([0-9]*\.?[0-9]*)", s)
    c = {}
    for e, a in toks:
        c[e] = c.get(e, 0) + (float(a) if a not in ("", ".") else 1.0)
    t = sum(c.values())
    return " ".join(f"{e}{v / t:.3f}" for e, v in sorted(c.items()) if v > 0)


def single(label):
    l = str(label).upper().replace(" ", "")
    return l in ("BCC", "SINGLEBCC", "A2", "BCC(A2)")


def main(out):
    os.makedirs(out, exist_ok=True)
    val = pd.read_csv(os.path.join(HERE, "..", "mpea_ascast_9el.csv"))
    val["key"] = val.composition.map(key)
    ent = pd.read_csv(os.path.join(FEAS, "mpea_in_scope_entries.csv"))
    ent = ent[ent.route == "CAST"].copy()
    ent["key"] = ent.composition_at_frac.map(key)
    ent = ent[ent.key.isin(val.key)]
    uni = pd.read_csv(os.path.join(FEAS, "union_in_scope_compositions.csv"))
    uni["key"] = uni.composition.map(key)
    ent.drop(columns=["smallest_set"]).to_csv(os.path.join(out, "entries.csv"), index=False)
    rows = []
    for _, v in val.iterrows():
        e = ent[ent.key == v.key]
        u = uni[uni.key == v.key]
        pe = u[u.source == "peivaste"].label.fillna("?").astype(str).tolist()
        ll = u[u.source == "vladimirchizh"].label.fillna("?").astype(str).tolist()
        m_single = sorted({c == "single BCC" for c in e["class"]})
        others = [(s, single(l)) for s, l in [("Peivaste", x) for x in pe] + [("LLM", x) for x in ll]]
        disagree_mpea = len(m_single) > 1
        o_single = {b for _, b in others}
        cross = bool(others) and (v.observed_class == "single BCC") not in o_single or \
            (len(o_single) == 2)
        rows.append({"composition": v.composition, "observed_class": v.observed_class,
                     "mpea_entries": len(e), "mpea_labels": " | ".join(f"{m} ({d})" for m, d in zip(e.microstructure, e.doi)),
                     "peivaste": " | ".join(pe), "llm": " | ".join(ll),
                     "mpea_conflict": disagree_mpea, "other_sources_disagree": cross})
    r = pd.DataFrame(rows)
    r.to_csv(os.path.join(out, "crosscheck.csv"), index=False)
    f = r[r.mpea_conflict | r.other_sources_disagree]
    f.to_csv(os.path.join(out, "flags.csv"), index=False)
    print(f"{len(r)} alloys, {len(ent)} MPEA observations; with Peivaste: {(r.peivaste != '').sum()}, "
          f"with LLM leads: {(r.llm != '').sum()}; flagged: {len(f)}")


if __name__ == "__main__":
    main(sys.argv[1])
