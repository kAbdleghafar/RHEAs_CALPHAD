"""
Measured strengths of alloys made of Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr only.

    python build_data.py MPEA_dataset.csv LEAK_DIR AERO_DIR GE_CSV

MPEA_dataset.csv  Borg et al., Sci. Data 7 (2020) 430 (CC BY 4.0)                             -> data/train.csv, data/train_hardness.csv
LEAK_DIR          Yadav, Zenodo 10.5281/zenodo.25487473, version 3 package (CC BY 4.0)         -> data/external.csv
AERO_DIR          de Queiroz et al., Zenodo 10.5281/zenodo.24642692, version 3 (CC BY 4.0)     -> data/external.csv
GE_CSV            Detor et al., Data Brief 45 (2022) 108582, figshare 17032760 (article CC BY) -> data/external_hardness.csv

Repeated tests of one alloy at one temperature with one route are averaged (median).
"""
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
E9 = "Cr Hf Mo Nb Ta Ti V W Zr".split()
GROUP = ["alloy", "system", "T_K", "route"]


def parse(f):
    x = {}
    for e, a in re.findall(r"([A-Z][a-z]?)([0-9.]*)", str(f).replace(" ", "")):
        x[e] = x.get(e, 0.0) + (float(a) if a else 1.0)
    s = sum(x.values())
    return {e: v / s for e, v in x.items() if v > 0} if s else {}


def name(x):
    return " ".join(f"{e}{x[e]:.3f}" for e in sorted(x))


def ok(x):
    return len(x) > 1 and set(x) <= set(E9)


def number(v):
    m = re.match(r"\s*([0-9.]+)", str(v))
    return float(m.group(1)) if m else float("nan")


def merge(d, value):
    g = d.groupby(GROUP, sort=False)
    r = g[value].agg(["median", "count", "min", "max"]).rename(columns={"median": value, "count": "tests"})
    r["doi"] = g.doi.agg(lambda s: ";".join(sorted(set(map(str, s)))))
    return r.reset_index()


def main(mpea, leak, aero, ge):
    d = pd.read_csv(mpea)
    d.columns = [re.sub(r"^\w+( ID)?: ", "", c) for c in d.columns]
    d["x"] = d.FORMULA.map(parse)
    d = d[d.x.map(ok)].copy()
    d["alloy"], d["system"] = d.x.map(name), d.x.map(lambda x: "-".join(sorted(x)))
    d["T_K"] = d["Test temperature ($^\\circ$C)"].astype(float) + 273.15
    d["route"] = d["Processing method"].fillna("OTHER").str.lower()
    d["YS_MPa"] = pd.to_numeric(d["YS (MPa)"], errors="coerce")
    t = merge(d[(d["Type of test"] == "C") & d.YS_MPa.notna()], "YS_MPa")
    t.round(4).to_csv(os.path.join(HERE, "data", "train.csv"), index=False)
    d["HV"] = pd.to_numeric(d["HV"], errors="coerce")
    h = d[d.HV.notna()].assign(T_K=298.15)
    h = merge(h, "HV")
    h.round(4).to_csv(os.path.join(HERE, "data", "train_hardness.csv"), index=False)
    print(f"train: {len(t)} strengths, {t.alloy.nunique()} alloys, {t.system.nunique()} systems; hardness {len(h)} values, {h.alloy.nunique()} alloys")

    p = pd.read_csv(os.path.join(leak, "records", "prospective_records_FINAL.csv"))
    p = pd.DataFrame(dict(x=p.composition_atpct.map(parse), T_K=p.temp_C + 273.15, YS_MPa=p.ys_MPa.map(number), test=p["mode"], route=p.processing, doi=p.doi, collection="Yadav " + p.record_id))
    a = pd.read_csv(os.path.join(aero, "data", "strength_determinations.csv"), encoding="utf-8", encoding_errors="replace")
    a = pd.DataFrame(dict(x=a.Composition.str.replace(r" at\.%.*", "", regex=True).map(parse), T_K=a.T_test_C + 273.15, YS_MPa=a.sigma_y_MPa.astype(float),
                          test=a.Test_mode.map({"compression": "C", "tension": "T"}), route=a.Condition, doi=a.DOI, collection="de Queiroz"))
    e = pd.concat([p, a], ignore_index=True)
    e = e[e.x.map(ok)].copy()
    e["alloy"], e["system"] = e.x.map(name), e.x.map(lambda x: "-".join(sorted(x)))
    r = e.route.str.lower()
    e["condition"] = e.route
    e["route"] = "other"
    e.loc[r.str.contains("as-cast"), "route"] = "cast"
    X = [parse(q) for q in t.alloy.unique()]
    e["alloy_in_training"] = [any(set(q) == set(x) and max(abs(q[k] - x[k]) for k in x) <= 0.015 for q in X) for x in e.x]
    e = e[["alloy", "system", "T_K", "route", "test", "YS_MPa", "alloy_in_training", "condition", "doi", "collection"]]
    e.round(4).to_csv(os.path.join(HERE, "data", "external.csv"), index=False)
    print(e.drop(columns=["doi", "condition"]).to_string())

    g = pd.read_csv(ge, encoding="utf-8-sig")
    c = {re.sub(r"\(at%\)", "", k): k for k in g.columns if k.endswith("(at%)")}
    g = g[(g[c["Re"]] == 0) & (g[c["Ru"]] == 0)].copy()
    g["x"] = [{k: w[c[k]] / sum(w[q] for q in c.values()) for k in c if w[c[k]] > 0} for _, w in g.iterrows()]
    g["alloy"], g["system"] = g.x.map(name), g.x.map(lambda x: "-".join(sorted(x)))
    g["HV"] = g["Hardness (GPa)"] / 9.80665e-3
    g = g.groupby(["alloy", "system"], sort=False).agg(HV=("HV", "mean"), samples=("HV", "size"), ductility_rank=("Ductility Ranking (0-5)", "mean")).reset_index()
    g["route"], g["T_K"] = "cast", 298.15
    g.round(3).to_csv(os.path.join(HERE, "data", "external_hardness.csv"), index=False)
    print(g.to_string())


if __name__ == "__main__":
    main(*sys.argv[1:])
