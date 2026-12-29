"""
Ternary parameters of Al-Mo-Nb (Oh & Lee, Calphad 92 (2026) 102919, Table 2) as rows of ../al_ternary_parameters.csv.   python make_rows.py shift|published|compounds > rows.csv
Sigma: paper (Al,Mo,Nb)0.533(Al,Mo,Nb)0.333(Mo,Nb)0.134 per mole of atoms, here 10:4:16 = their sublattices 2, 3, 1. A15 M3Al -> (1)(3).
The paper builds on Al-Mo of Du et al. 2009 and Mo-Nb of Xiong et al. 2004, RHEA10 on Cupid et al. 2010 and Chevalier 1980; Al-Nb is the same. shift (rule 2 of ../next_ternaries/README.md):
solutions get 3*(L0 there - L0 here) on all orders, compounds 2*(difference of the endmember) on L0 of the sublattice that mixes. Du's values: supplement of 18Wit; Xiong's: as printed in MatCalc mc_ti.
Endmembers without Al: +5 kJ/mol of atoms in A15 and sigma, as in the paper; the usual +10 in Al3M (rule 6). Not taken: L(hcp; Mo,Nb,Ti) and G(TiAl; Mo:Nb), which have no Al, and their Al-Mo endmembers of sigma.
"""
import csv
import sys

mode = sys.argv[1]
s = mode == "shift"
SRC = "26Oh + this work"
GH = {"AL": "GHSERAL", "MO": "GHSERMO", "NB": "GHSERNB"}
D = {"BCC_A2": (-75938.8 + 73113.2883 - 68202.6 + 37868.7, 10.8187 - 22.7704371 + 29.85596 - 3.08423),
     "LIQUID": (-96235.7 + 148756.738 + 15253.7 + 37868.7, 20.9416 - 60.614292 - 3.08423),
     "HCP_A3": (-43610 + 146174.503, -75.6992933),
     "AL3M_D022": (-77176 + 77690.069, -436 + 425.7495), "ALM3_A15": (-95830.9 + 84723.8964, 2.0081 - 13.3577444), "AL3MO": (-143196.7 + 143710.769, 30.6912 - 40.9417405),
     "AL4M": (-138851.8 + 141877.438, 23.112 - 35.4373736), "AL8MO3": (-432556.9 + 432300, 99.1737 - 128.341056)}
P = [("ALM3_A15", (1, 3), "AL:MO,NB", 0, -146101, 38.571), ("ALM3_A15", (1, 3), "AL:MO,NB", 1, 20000, 0),
     ("ALM3_A15", (1, 3), "AL,MO:MO,NB", 0, -181825, 25), ("ALM3_A15", (1, 3), "AL,NB:MO,NB", 0, -181825, 25), ("ALM3_A15", (1, 3), "NB:MO", 0, 20000, 0), ("ALM3_A15", (1, 3), "MO:NB", 0, 20000, 0),
     *[("SIGMA_D8B", (10, 4, 16), c, 0, 150000, 0) for c in "AL:MO:NB NB:MO:AL AL:NB:MO MO:NB:AL MO:MO:NB NB:MO:MO NB:MO:NB MO:NB:MO NB:NB:MO MO:NB:NB".split()],
     ("SIGMA_D8B", (10, 4, 16), "AL:NB:MO,NB", 0, -86912.5 * 30, 12.5 * 30), ("SIGMA_D8B", (10, 4, 16), "AL:NB:AL,MO", 0, -97730 * 30, 10 * 30),
     ("AL3M_D022", (3, 1), "AL:MO,NB", 0, -109051, 21.25), ("AL3M_D022", (3, 1), "AL:MO,NB", 1, 112737.5, -37.5), ("AL3M_D022", (3, 1), "AL,MO:MO,NB", 0, -200000, 0), ("AL3M_D022", (3, 1), "AL,NB:MO,NB", 0, -200000, 0),
     ("AL3MO", (3, 1), "AL:NB", 0, 20000, 0), ("AL3MO", (3, 1), "AL:MO,NB", 0, -390929, 71.43), ("AL4M", (4, 1), "AL:NB", 0, 25000, 0), ("AL4M", (4, 1), "AL:MO,NB", 0, -341825, 25),
     ("AL8MO3", (8, 3), "AL:NB", 0, 55000, 0), ("AL8MO3", (8, 3), "AL:MO,NB", 0, -540913, 12.5), ("AL8MO3", (8, 3), "AL:MO,NB", 1, -319325, 25)]
if mode != "compounds":
    P += [("BCC_A2", (1,), "AL,MO,NB:VA", o, a, b) for o, (a, b) in enumerate(((-72000, 0), (-36350, -50), (-80000, 0)))]
    P += [("LIQUID", (1,), "AL,MO,NB", o, a, b) for o, (a, b) in enumerate(((-70000, -50), (-90391, -36.16), (-90391, -36.16)))]
    P += [("HCP_A3", (1,), "AL,MO,NB:VA", 0, -303520, 240)]
w = csv.writer(sys.stdout)
for p, sites, c, o, a, b in P:
    end = "," not in c
    if s and p in D and (len(sites) == 1 or (c == "AL:MO,NB" and o == 0)):
        n = 3 if len(sites) == 1 else 2
        a += n * D[p][0]; b += n * D[p][1]
    ex = f"{a:.10g}" + (f"{b:+.8g}*T" if b else "")
    if end:
        ex += "".join(f"+{n}*{GH[e]}" for n, e in zip(sites, c.split(":")))
    w.writerow([p, c, "G" if end else "L", o, ex, 1, SRC if "AL" in c else "estimate (convention)", "adopted", "Al-Mo-Nb (almonb/README.md)"])
