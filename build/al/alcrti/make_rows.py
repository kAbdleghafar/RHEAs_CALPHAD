"""
Ternary parameters of Al-Cr-Ti from the supplementary file of V.T. Witusiewicz et al., J. Alloys Compd. 644 (2015) 939, doi:10.1016/j.jallcom.2015.04.231, in the form of ../al_ternary_parameters.csv.

    python make_rows.py SOURCE.tdb              appends to ../al_ternary_parameters.csv and ../b2_parameters.csv (once)

The binaries Al-Cr and Al-Ti of the source are those of RHEA10. Cr-Ti differs (Cupid et al. 2011 there, Flores et al. 2024 here): solution phases get 3*(L0 there - L0 here) on every ternary order,
which leaves the energy at the equimolar composition as published; Laves phases get 2*(G(Cr2Ti) there - here) on L0(Al,Cr:Ti), which leaves the energy of the half-filled cell as published.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = {"AL3TI_H": "AL3M_D022", "AL3TI_L": "AL3TI_LT", "AL8CR5_ALPHA": "AL8CR5_D810", "AL8CR5_BETA": "AL8CR5_D82", "ALCR2": "ALCR2_C11B", "X_PHASE": "ALCR_X", "AL11CR2": "AL5CR", "T1": "TAU_L12"}
FACTOR = {"AL11CR2": "0.5"}
SHIFT = {"BCC_A2": "37467", "LIQUID": "36888", "HCP_A3": "22038", "C14_LAVES": "47798-17.21*T", "C15_LAVES": "2*(27931.146-11.25539*T)", "C36_LAVES": "2*(25954.307-9.89532*T)"}
txt = open(sys.argv[1]).read()
rows, b2, seen = [], [], {}
for typ, ph, cons, order, expr in re.findall(r"PARAMETER (\w+)\((\w+),([^;]*);(\d)\)\s*298\.15\s*([^;]*);", txt):
    arr = [sorted(c.strip().split(",")) for c in cons.split(":")]
    els = {e for c in arr for e in c} - {"VA", "*"}
    if ph == "GAS" or typ != "G":
        continue
    laves, solution = "LAVES" in ph, ph in ("BCC_A2", "LIQUID", "HCP_A3", "FCC_A1", "BCC_B2")
    new = NAME.get(ph, ph)
    if new != "TAU_L12":                                             # the ternary phase is taken completely
        if "CR" not in els and not (els == {"AL", "TI"} and "CR" in ph and not solution and not laves):
            continue                                                 # there already, except Al:Ti in the Al-Cr compounds
        if els == {"CR"} and new not in ("AL5TI2", "ALTI3_D019", "ALTI_L10"):
            continue
    if els == {"AL", "CR"} and not (new in ("AL3M_D022", "AL3TI_LT", "AL2TI", "AL5TI2", "AL5TI3", "ALTI3_D019", "ALTI_L10", "TAU_L12")):
        continue                                                     # binary Al-Cr is there already
    if els == {"CR", "TI"} and (laves or solution):
        continue                                                     # binary Cr-Ti of RHEA9
    if new in ("ALTI_L10",):
        arr = [c for c in arr if c != ["VA"]]
    if new == "ALTI3_D019":
        arr = arr[::-1]
    typ = "L" if any(len(c) > 1 for c in arr) else "G"
    val = re.sub(r"\s+", "", expr).replace("LN(", "log(").lstrip("+")
    note = ""
    if laves and arr == [["AL", "CR"], ["TI"]] or els == {"AL", "CR", "TI"} and ph in ("BCC_A2", "LIQUID", "HCP_A3"):
        val, note = f"{val}+{SHIFT[ph]}", "changed for the Cr-Ti of RHEA9 (alcrti/README.md)"
    if ph == "BCC_B2":
        b2.append(tuple(tuple(c) for c in arr[:2]) + (order, val))
        continue
    seen[new, ":".join(",".join(c) for c in arr), typ, order] = [val, FACTOR.get(ph, "1"), "15Wit" + (" + this work" if note else ""), "adopted", note]      # a repeated parameter: the last one
# Al2Ti of the Laves phases is written without Cr in the source
for p, val in (("C14_LAVES", "GHSERTI+2*GHSERAL-71552+24.6*T-4.5*T*log(T)+0.008*T**2"), ("C15_LAVES", "GHSERTI+2*GHSERAL"), ("C36_LAVES", "GHSERTI+2*GHSERAL")):
    seen[p, "AL:TI", "G", "0"] = [val, "1", "15Wit", "adopted", ""]
if any("15Wit" in r["source"] for r in csv.DictReader(open(os.path.join(HERE, "..", "al_ternary_parameters.csv")))):
    raise SystemExit("already there")
with open(os.path.join(HERE, "..", "al_ternary_parameters.csv"), "a", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([*k, *r] for k, r in seen.items())
done = set()
with open(os.path.join(HERE, "..", "b2_parameters.csv"), "a", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    for a, b, order, val in b2:
        if frozenset((a, b)) not in done and len(a) + len(b) == 3:
            done.add(frozenset((a, b)))
            a, b = (a, b) if len(a) == 2 else (b, a)
            w.writerow([f"{','.join(a)}:{','.join(b)}", "L", order, val, "15Wit", "adopted", "ternary"])
print(len(seen), "parameters,", len(done), "for B2")
