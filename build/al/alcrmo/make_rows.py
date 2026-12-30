"""
Ternary parameters of Al-Cr-Mo (Wang et al., J. Phase Equilib. Diffus. 45 (2024) 18, Table 4) as rows of ../al_ternary_parameters.csv.   python make_rows.py shift|published|compounds > rows.csv
The paper builds on Al-Cr of Liang et al. 2008 and Al-Mo of Du et al. 2009, RHEA10 on Witusiewicz 2015 and Cupid 2010; Cr-Mo is the same. shift: as in ../almonb/make_rows.py.
Not taken: Mo in Al8Cr5 (RHEA10 has other sublattices) and the new phase eta, Al3(Cr,Mo); both have at least 58 at.% Al.
"""
import csv
import sys

mode = sys.argv[1]
s = mode == "shift"
GH = {"AL": "GHSERAL", "CR": "GHSERCR", "MO": "GHSERMO"}
# source - RHEA10: L0(Al,Cr) + L0(Al,Mo) for solutions, endmember Al:Mo for compounds
D = {"BCC_A2": (-58257.5 + 49696 - 75938.8 + 73113.2883, 8.4407 + 12.253 + 10.8187 - 22.7704371), "LIQUID": (-37139.1 + 26986 - 96235.7 + 148756.738, 2.011 + 20.334 + 20.9416 - 60.614292),
     "ALM3_A15": (-95830.9 + 84723.8964, 2.0081 - 13.3577444), "AL8MO3": (-432556.9 + 432300, 99.1737 - 128.341056)}
P = [("ALM3_A15", (1, 3), "AL:CR", 0, -21365, 5), ("ALM3_A15", (1, 3), "MO:CR", 0, 20000, 0), ("ALM3_A15", (1, 3), "AL,MO:CR", 0, -17365, 5),
     ("ALM3_A15", (1, 3), "AL:CR,MO", 0, -71555, 35), ("ALM3_A15", (1, 3), "AL:AL,CR,MO", 0, -604600, 200),
     ("AL8MO3", (8, 3), "AL:CR", 0, -8000, 0), ("AL8MO3", (8, 3), "AL:CR,MO", 0, -337300, 100)]
if mode != "compounds":
    P += [("BCC_A2", (1,), "AL,CR,MO:VA", o, a, b) for o, (a, b) in enumerate(((0, 0), (-43810, -30), (87300, -100)))]
    P += [("LIQUID", (1,), "AL,CR,MO", o, a, b) for o, (a, b) in enumerate(((-581900, 300), (209125, -125), (177300, -100)))]
# not in the paper: keeps Cr off the Nb site of A15, fitted to Al-Cr-Nb (../next_ternaries/README.md); Al-Cr-Nb of RHEA10 has Cr on the Al site
P += [("ALM3_A15", (1, 3), "AL:CR,NB", 0, 250000, 0)]
w = csv.writer(sys.stdout)
for p, sites, c, o, a, b in P:
    end = "," not in c
    if s and (len(sites) == 1 or c == "AL:CR,MO"):
        n = 3 if len(sites) == 1 else 2
        a += n * D[p][0]; b += n * D[p][1]
    ex = f"{a:.10g}" + (f"{b:+.8g}*T" if b else "")
    if end:
        ex += "".join(f"+{n}*{GH[e]}" for n, e in zip(sites, c.split(":")))
    w.writerow([p, c, "G" if end else "L", o, ex, 1, "this work (fit to Al-Cr-Nb)" if "NB" in c else ("24Wan2" + (" + this work" if s else "")) if "AL" in c else "estimate (convention)", "adopted", "Al-Cr-Mo (alcrmo/README.md)"])
