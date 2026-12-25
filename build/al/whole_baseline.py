"""
How often would "one disordered bcc phase, nothing else" be the right phase set? Baseline for the score of whole phase sets (93 states, same rows and rules as the five score scripts).
    python whole_baseline.py > whole_baseline.txt
"""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda *p: list(csv.DictReader(open(os.path.join(H, *p)))); one = lambda r, *k: any(r.get(q, "")[:1] == "1" for q in k)
R = {}
k = {}
for r in rd("test", "kozlik2026_measured.csv"): k.setdefault(r["alloy"], []).append(r)
k = {a: q for a, q in k.items() if float(next(r for r in q if r["row"] == "valid")["Al"] or 0) > 1}
R["test A (Kozlik)"] = [{w for r in q for w in r["label"].split() if w != "porosity"} <= {"BCC", "B2"} for q in k.values()]                       # bcc and B2 count as one phase there
s = {}
for r in rd("test", "superalloys_measured.csv"): s.setdefault((r["alloy"], r["T_K"]), set()).add(r["phase"])
R["test D (superalloys)"] = [q - {"overall"} == {"bcc"} for (a, T), q in s.items() if not (a.endswith("Zr0.5") and T == "1473")]
R["test2"] = [not one(r, "two_bcc", "B2", "laves", "a15") for r in rd("test2", "phases_measured.csv") if r["seen"] == "0"]
R["test3"] = [not one(r, "AlZr", "B2", "NbTa_bcc", "sigma_like") for r in rd("test3", "alloys.csv") if r["seen"] == "0"]
for n in ("test4", "test5"):
    old = {(r["id"], r["T_K"]) for r in rd(n, "seen.csv") if one(r, "seen", "related")}
    R[n] = [one(r, "single") and not (one(r, "B2") and r["cooled"] != "1") for r in rd(n, "alloys.csv") if (r["id"], r["T_K"]) not in old and not one(r, "extra")]
assert [len(v) for v in R.values()] == [26, 7, 28, 6, 14, 12]
for n, v in R.items(): print(f"{n:22s} {sum(v)} of {len(v)}")
print(f"{'all':22s} {sum(map(sum, R.values()))} of {sum(map(len, R.values()))}")
