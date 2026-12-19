"""
Score RHEA9 against the annealed benchmark.

    python score_annealed.py annealed_rhea9.csv annealed_validation.md

Class: single bcc vs multiphase at the anneal temperature. Phase type: each named second phase
in the observation (Laves, HCP, a second BCC) must be among the predicted phases; 'Sec.' only
requires some second phase. Rows with exclude = True are reported but left out of the scores.
"""
import re
import sys

import pandas as pd


def obs_types(o):
    t = set()
    if "Laves" in o:
        t.add("Laves")
    if "HCP" in o:
        t.add("HCP")
    if re.search(r"2BCC|BCC\+BCC", o):
        t.add("BCC#2")
    return t


def pred_types(p):
    t = set()
    if "LAVES" in p:
        t.add("Laves")
    if "HCP" in p:
        t.add("HCP")
    if "BCC_A2#2" in p:
        t.add("BCC#2")
    return t


def main(path, out):
    d = pd.read_csv(path)
    d["note"] = d["note"].fillna("")
    d["obs_single"] = d.observed.str.strip() == "BCC"
    d["pred_single"] = d.predicted == "BCC_A2"
    d["class_ok"] = d.obs_single == d.pred_single
    def type_ok(r):
        if r.obs_single:
            return r.pred_single
        if r.pred_single:
            return False
        return obs_types(r.observed) <= pred_types(r.predicted)   # 'Sec.' alone: any second phase
    d["type_ok"] = d.apply(type_ok, axis=1)
    u = d[~d.exclude]
    s, m = u[u.obs_single], u[~u.obs_single]
    L = ["# Annealed-alloy benchmark: RHEA9 at the heat-treatment temperature\n",
         f"{len(d)} entries ({len(u)} scored, {len(d) - len(u)} excluded as probably not the equilibrium state).\n",
         "| | predicted single BCC | predicted multiphase |", "|---|---|---|",
         f"| observed single BCC | {int(s.pred_single.sum())} | {int((~s.pred_single).sum())} |",
         f"| observed multiphase | {int(m.pred_single.sum())} | {int((~m.pred_single).sum())} |",
         f"\nclass accuracy {u.class_ok.mean():.2f}; single-BCC recall {s.pred_single.mean():.2f}; "
         f"multiphase recall {(~m.pred_single).mean():.2f}; "
         f"second-phase type matched in {int(m.type_ok.sum())}/{len(m)} multiphase entries\n",
         "## All entries\n"]
    cols = ["alloy", "T_K", "process", "observed", "predicted", "laves_frac", "hcp_frac", "T_solvus_K",
            "first_second_phase", "class_ok", "type_ok", "exclude", "note"]
    L.append(d[cols].to_markdown(index=False))
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L[:8]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
