"""
Scan of the interaction of Al and V next to Zr on the Laves sites.   python scan_v.py DB.tdb OUT.csv C14 C15 [C14 C15 ...]   (values of L0(Al,V:Zr) in kJ per formula unit)
"""
import csv, os, re, sys
from pycalphad import Database
from check_v import H, calc, score
text = open(sys.argv[1]).read(); q = sys.argv[3:]; rows = list(csv.DictReader(open(os.path.join(H, "alvzr_alloys.csv")))); out = open(sys.argv[2], "a")
for v14, v15 in zip(q[::2], q[1::2]):
    t = text
    for p, v in (("C14", v14), ("C15", v15)):
        t, n = re.subn(rf"(PARAMETER L\({p}_LAVES,AL,V:ZR;0\) 298\.15 )[^;]*;", rf"\g<1>{1000 * float(v):.0f};", t); assert n == 1
    db = Database.from_string(t, fmt="tdb"); ok, dx, bad = 0, [], []
    for a in rows:
        x = {e: float(a[e]) for e in ("Al", "V", "Zr")}; x["Al"] += 100 - sum(x.values()); r = calc(db, x, float(a["T_K"])); o, xc = score(a, r); ok += o
        if a["x_C14"] and xc and a["kind"] == "side": dx.append(xc[0] - float(a["x_C14"]))
        if not o: bad.append(f"{a['alloy']}: " + "+".join(f"{p}{100 * f:.0f}" for p, f, c in r))
    print(v14, v15, ok, len(dx), " ".join(f"{q:+.2f}" for q in dx), "; ".join(bad), sep=",", file=out, flush=True)
