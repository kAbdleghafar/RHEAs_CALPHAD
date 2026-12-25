"""
B2 present or not, version 11, over all heat-treated test states with Al for which the authors examined order at temperature or after quenching.
Each state once; test A (as-cast and cooled XRD) is left out. 'cooled': furnace-cooled samples, order may have formed on cooling.

    python b2_score.py > b2_v11.txt        (reads only stored results, nothing is calculated)
"""
import csv
import json

rd = lambda p: list(csv.DictReader(open(p)))
has = lambda rows: any(r["phase"] == "B2_BCC" and float(r["order"] or 0) > .05 and float(r["mole_percent"]) >= 1 for r in rows)
T = []
calc, meas = rd("test/v11_superalloys.csv"), rd("test/superalloys_measured.csv")
for a, t in dict.fromkeys((r["alloy"], r["T_K"]) for r in meas):
    if (a, t) == ("AlMo0.5NbTa0.5TiZr0.5", "1473"):        # order at temperature not known (test/README.md)
        continue
    st = [r for r in meas if (r["alloy"], r["T_K"]) == (a, t) and r["phase"] != "overall"]
    T.append(("superalloys", a, t, any("B2" in r["phase"] + r["structure"] for r in st),
              has([r for r in calc if r["alloy"] == a and float(r["T_K"]) == float(t)]), ""))
calc = rd("test2/v11_phases_result.csv")
for r in rd("test2/phases_measured.csv"):
    if r["B2"]:
        q = next(x for x in calc if x["alloy"] == r["alloy"] and float(x["T_K"]) == float(r["T_K"]))
        T.append(("test2", r["alloy"], r["T_K"], r["B2"][0] == "1", any(p[0] == "B2_BCC" and p[3] > .05 and p[1] >= .01 for p in json.loads(q["phases"])), ""))
calc = rd("test3/v11_result.csv")
for r in rd("test3/alloys.csv"):
    if r["B2"] and r["seen"] != "1":
        T.append(("test3", r["alloy"], r["T_K"], r["B2"][0] == "1", has([x for x in calc if (x["alloy"], x["T_K"]) == (r["alloy"], r["T_K"])]), ""))
for n in ("test4", "test5"):
    calc = rd(n + "/v11_result.csv")
    for r in rd(n + "/alloys.csv"):
        if r["B2"] and r.get("extra") != "1" and r["id"] != "AlNbZrTi":        # AlNbZrTi is also in test C
            T.append((n, r["id"], r["T_K"], r["B2"][0] == "1", has([x for x in calc if (x["id"], x["T_K"]) == (r["id"], r["T_K"])]), "cooled" if r["cooled"] == "1" else ""))
for t in T:
    print(f"{t[0]:12s} {t[1]:28s} {t[2]:>6s} K  measured {'B2' if t[3] else '- '}  calculated {'B2' if t[4] else '- '}  {'right' if t[3] == t[4] else 'WRONG'} {t[5]}")
for name, q in (("all", T), ("without furnace-cooled samples", [t for t in T if not t[5]])):
    print(f"{name}: right {sum(t[3] == t[4] for t in q)} of {len(q)}; B2 found in {sum(t[3] and t[4] for t in q)} of {sum(t[3] for t in q)}; "
          f"no B2 in {sum(not t[3] and not t[4] for t in q)} of {sum(not t[3] for t in q)}")
