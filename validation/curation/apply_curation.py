"""
Apply overrides.csv to the MPEA as-cast observations of the 62 validation alloys and write
  out/entries_curated.csv   one row per observation (alloy, paper), MPEA and curated labels;
  ../mpea_ascast_9el.csv    observed_class / observed_microstructure / conflict from the curated
                            labels, plus observed_class_mpea and curation_status;
  ../mpea_ascast_9el_calphad.csv  the same columns updated (the CALPHAD columns are unchanged).
Override rows with status 'added' are observations that are not in the MPEA dataset; they are
appended. Alloy class = majority over its observations; disputed observations do not vote unless all are
disputed; ties -> multiphase. Status 'conflict' if the voting observations disagree.

    python apply_curation.py
"""
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from crosscheck import key  # noqa: E402
sys.path.insert(0, os.path.join(HERE, "..", "..", "feasibility"))
from count_mpea import label_class  # noqa: E402


def cls(m):
    m = re.sub(r"\([a-z]+\)", "", m)  # mechanism tags: (martensite), (segregation), (metastable)
    return "single HCP" if m == "HCP" else label_class(m)


def main():
    e = pd.read_csv(os.path.join(HERE, "out", "entries.csv"))
    o = pd.read_csv(os.path.join(HERE, "overrides.csv"))
    o["key"] = o.composition.map(key)
    add = o[o.status == "added"]
    e = pd.concat([e, pd.DataFrame({
        "route": "CAST", "composition_at_frac": add.composition, "doi": add.doi, "key": add.key,
        "system": add.composition.map(lambda c: "-".join(t.rstrip("0123456789.") for t in c.split())),
    })], ignore_index=True)
    e = e.merge(o[["key", "doi", "curated_microstructure", "status", "evidence"]], on=["key", "doi"], how="left")
    e["curated_microstructure"] = e.curated_microstructure.fillna(e.microstructure)
    e["status"] = e.status.fillna("unverified")
    e["curated_class"] = e.curated_microstructure.map(cls)
    e.rename(columns={"microstructure": "mpea_microstructure", "class": "mpea_class"}).drop(columns=["key"]).to_csv(
        os.path.join(HERE, "out", "entries_curated.csv"), index=False)
    alloy = {}
    for k, g0 in e.groupby("key"):
        g = g0[g0.status != "disputed"] if (g0.status != "disputed").any() else g0
        n_single = (g.curated_class == "single BCC").sum()
        multi = g[g.curated_class != "single BCC"].curated_class
        if n_single > len(g) / 2:
            c = "single BCC"
        else:
            c = multi.mode().iloc[0]
        st = ("conflict" if 0 < n_single < len(g) else
              "disputed" if (g0.status == "disputed").any() else
              "corrected" if (g0.status == "corrected").any() else
              "confirmed" if (g0.status == "confirmed").any() else "unverified")
        alloy[k] = (c, " | ".join(sorted(set(g0.curated_microstructure))), 0 < n_single < len(g), st)
    for fn in ("mpea_ascast_9el.csv", "mpea_ascast_9el_calphad.csv"):
        p = os.path.join(HERE, "..", fn)
        d = pd.read_csv(p)
        k = d.composition.map(key)
        if "observed_class_mpea" not in d:
            d.insert(d.columns.get_loc("observed_class") + 1, "observed_class_mpea", d.observed_class)
        d["observed_class"] = [alloy[x][0] for x in k]
        d["observed_microstructure"] = [alloy[x][1] for x in k]
        d["conflict"] = [alloy[x][2] for x in k]
        d["curation_status"] = [alloy[x][3] for x in k]
        d.to_csv(p, index=False)
    s = pd.Series({k: v[3] for k, v in alloy.items()}).value_counts()
    print(s.to_string())
    ch = d[d.observed_class != d.observed_class_mpea][["composition", "observed_class_mpea", "observed_class"]]
    print(ch.to_string())


if __name__ == "__main__":
    main()
