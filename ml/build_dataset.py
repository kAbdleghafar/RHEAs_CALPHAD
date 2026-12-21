"""
Assemble the as-cast training set for the phase classifier (TASKS item 11).

Two tiers, both inside Cr-Hf-Mo-Nb-Ta-Ti-V-W-Zr:
  A  the 62 curated as-cast alloys of ../validation/mpea_ascast_9el_calphad.csv (MPEA dataset,
     labels checked in ../validation/curation/). Processing route and DOI known.
  B  alloys of the Peivaste et al. 2023 compilation (via ../feasibility/out/union_in_scope_compositions.csv)
     that are not in tier A. No processing route and no DOI per record: weaker labels.
     Label = majority over the compilation's records (ties -> multiphase); amorphous-only alloys
     are dropped and AM records do not vote.
  C  new alloys from the user-supplied spreadsheet "Verified As-Cast RHEA Phase Dataset (2010-2025)":
     rows of sheet_review.csv with verdict 'new', i.e. label checked against the full text of the
     paper. 'doubtful' marks alloys whose second phase is reported but doubtfully identified.
The LLM-extracted set is not used for labels (see ../feasibility/README.md).

Target: multiphase = 1, single BCC = 0.

    python build_dataset.py      -> data/tierA.csv, data/tierB_labels.csv, data/tierB_screen_input.csv,
                                     data/tierC_labels.csv, data/tierC_screen_input.csv
Then screen tiers B and C with RHEA9 (data/tierB_calphad.csv, data/tierC_calphad.csv) and run features.py.
"""
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "validation", "curation"))
from crosscheck import key  # noqa: E402

ELEMENTS = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]


def fractions(k):
    x = {e: float(v) for e, v in re.findall(r"([A-Z][a-z]?)([0-9.]+)", k)}
    s = sum(x.values())
    return {e: x.get(e, 0.0) / s for e in ELEMENTS}


def main():
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    a = pd.read_csv(os.path.join(ROOT, "validation", "mpea_ascast_9el_calphad.csv"))
    a["key"] = a.composition.map(key)
    a["multiphase"] = (a.observed_class != "single BCC").astype(int)
    a["tier"] = "A"
    a.to_csv(os.path.join(HERE, "data", "tierA.csv"), index=False)

    u = pd.read_csv(os.path.join(ROOT, "feasibility", "out", "union_in_scope_compositions.csv"))
    u = u[u.source == "peivaste"].copy()
    u["key"] = u.composition.map(key)
    u = u[u.key.map(lambda k: set(re.findall(r"[A-Z][a-z]?", k)) <= set(ELEMENTS))]
    u = u[~u.key.isin(set(a.key)) & (u.label != "AM")]
    rows = []
    for k, g in u.groupby("key"):
        single = (g.label == "BCC").sum()
        multi = len(g) - single
        rows.append(dict(key=k, composition=k, n_records=len(g), n_single=int(single), n_multi=int(multi),
                         labels=" | ".join(sorted(set(g.label))), subsources=" | ".join(sorted(set(g.extra))),
                         multiphase=int(multi >= single), mixed=bool(single and multi), tier="B",
                         **fractions(k)))
    b = pd.DataFrame(rows)
    b.to_csv(os.path.join(HERE, "data", "tierB_labels.csv"), index=False)
    b[["composition"] + ELEMENTS].to_csv(os.path.join(HERE, "data", "tierB_screen_input.csv"), index=False)
    c = pd.read_csv(os.path.join(HERE, "sheet_review.csv"), keep_default_na=False)
    c = c[c.verdict == "new"]
    assert not c.key.duplicated().any() and not (set(c.key) & (set(a.key) | set(b.key)))
    c = pd.DataFrame([dict(key=r.key, composition=r.key, formula=r.formula, doi=r.doi,
                           multiphase=int(r.multiphase), mixed=False, doubtful="doubtful" in r.note, tier="C",
                           **fractions(r.key)) for r in c.itertuples()])
    c.to_csv(os.path.join(HERE, "data", "tierC_labels.csv"), index=False)
    c[["composition"] + ELEMENTS].to_csv(os.path.join(HERE, "data", "tierC_screen_input.csv"), index=False)
    print(f"tier A: {len(a)} alloys, {a.multiphase.sum()} multiphase")
    print(f"tier B: {len(b)} alloys, {b.multiphase.sum()} multiphase, {b.mixed.sum()} with mixed records")
    print(f"tier C: {len(c)} alloys, {c.multiphase.sum()} multiphase, {c.doubtful.sum()} doubtful")


if __name__ == "__main__":
    main()
