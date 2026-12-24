"""
Refit of the transferred Al-Mo-Zr terms, one constant at a time.   python scan_m.py DB.tdb OUT.csv "C15=a D022=b B33=c TAU=d C14=e" [...]     constants in kJ per mole of formula, added to L0(AL,MO:ZR) of C15, C14 and AlZr, L0(AL:MO,ZR) of Al3M D0_22 and G of AlMo4Zr9
"""
import csv, os, re, sys
from pycalphad import Database
from check_m import calc, read, score
KEY = {"C15": r"L\(C15_LAVES,AL,MO:ZR;0\)", "C14": r"L\(C14_LAVES,AL,MO:ZR;0\)", "D022": r"L\(AL3M_D022,AL:MO,ZR;0\)", "B33": r"L\(ALM_B33,AL,MO:ZR;0\)", "TAU": r"G\(ALMO4ZR9,AL:MO:ZR;0\)"}
text = open(sys.argv[1]).read(); g = read(); only = os.environ.get("ALLOYS", "").split()
for spec in sys.argv[3:]:
    t = text
    for q in spec.split():
        k, w = q.split("="); t, n = re.subn(r"(PARAMETER " + KEY[k] + r" 298\.15 )", rf"\g<1>{1000 * float(w):+.0f}+", t); assert n == 1, k
    t = t.replace(" 298.15 +", " 298.15 ").replace("+-", "-"); db = Database.from_string(t, fmt="tdb"); ok, bad, dev = 0, [], []
    for a, q in g.items():
        if only and a not in only: continue
        r = calc(db, q["x"], q["T"]); o, d = score(q, r); ok += o; dev += d.values(); full = os.environ.get("FULL"); full and print("   ", int(o), a, " + ".join(f"{p} {100 * f:.0f}% " + "/".join(f"{c[e]:.0f}" for e in ("Al", "Mo", "Zr")) for p, f, c in r), file=open(sys.argv[2], "a"))
        if not o: bad.append(f"{a}:" + "+".join(f"{p}{100 * f:.0f}" for p, f, c in r))
    print(f"{spec} | {ok} | {len(dev)} {sum(dev) / len(dev):.1f} | " + " ".join(bad), file=open(sys.argv[2], "a"), flush=True)
