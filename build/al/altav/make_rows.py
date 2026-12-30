"""
Ternary parameters of Al-Ta-V (Wang et al., J. Phase Equilib. Diffus. 45 (2024) 156, database file of the supplement) as rows of ../al_ternary_parameters.csv.   python make_rows.py published|compounds > rows.csv
Values per mole of atoms as in the file. Site order is the same as here, except that V2Ta is not taken: the Al-Ta end of C14 and C15 in RHEA10 is from DFT cells and 10 to 20 kJ/mol of atoms below the paper's.
Al-Ta is the same as in RHEA10 except for L0(bcc) (../build_rhea10.py, CHANGED); Al-V and Ta-V are close. compounds: without bcc and liquid.
L0(sigma; AL:TA:TA,V) is 16561.1-38.093*T+0.06*T**2 in the printed table and -138.093*T in the file; the file is used, it gives the measured sigma. V on the Al site of Al3M (V:TA) is not taken: no other system of RHEA10 has it, and Al3Nb of Al-Nb-V becomes poorer in Al. Endmembers without Al: +5 kJ/mol of atoms in sigma, +10 in the others, if the paper has less (rule 6 of ../next_ternaries/README.md).
"""
import csv
import sys

mode = sys.argv[1]
GH = {"AL": "GHSERAL", "TA": "GHSERTA", "V": "GHSERVV"}
PH = {"D022": ("AL3M_D022", (3, 1), 4), "SIG": ("SIGMA_D8B", (10, 4, 16), 30), "69": ("AL69TA39", (69, 39), 108), "PHI": ("AL38TA48", (38, 48), 43), "TAU": ("TAU_ALTAV", (.54, .323, .137), 1), "BCC": ("BCC_A2", (1,), 1), "LIQ": ("LIQUID", (1,), 1)}
P = [("D022", "AL:TA,V", 0, -43095, 15.0), ("D022", "AL:TA,V", 1, -23115, 5.0), ("D022", "AL:TA,V", 2, -22956.2, 6.25), ("SIG", "AL:TA:V", 0, 4522.7, -5.333), ("SIG", "TA:TA:V", 0, -3333.3, 0.0),
     ("SIG", "AL:V:AL", 0, 2218.12, 0.0), ("SIG", "AL:V:TA", 0, 5000, 0.0), ("SIG", "AL:V:V", 0, -7136.56, 0.0), ("SIG", "TA:V:AL", 0, 5000, 0.0), ("SIG", "TA:V:TA", 0, 10801.28, 0.0), ("SIG", "TA:V:V", 0, 14273.12, 0.0), ("SIG",
     "AL:TA:TA,V", 0, 16561.1, -138.093, 0.06), ("SIG", "AL:TA:TA,V", 1, 93375.0, -41.6667), ("SIG", "AL:TA:TA,V", 2, -169421.7, 101.6667), ("SIG", "AL,TA:TA:V", 0, -36915.0, 21.6667), ("SIG", "AL,TA:TA:V", 1, 11320.0, -6.6667),
     ("SIG", "AL,TA:TA:V", 2, 36219.2, -25.8333), ("SIG", "AL:TA:AL,TA,V", 0, -254480.0, 93.3333), ("69", "AL:V", 0, 18395, -15.0), ("69", "TA:V", 0, -3730, 10.0), ("69", "AL:TA,V", 0, -83190, 30.0), ("69", "AL:TA,V", 1, -70460,
     20.0), ("69", "AL,TA:V", 0, -51825, 25.0), ("69", "AL,TA:V", 1, -51825, 25.0), ("69", "V:AL", 0, 0, 0.0), ("69", "V:TA", 0, 10000, 0.0), ("69", "V:V", 0, 12000, 0.0), ("69", "AL,V:TA,V", 0, 1825, -25.0), ("69", "AL,V:TA,V",
     1, 11825, -25.0), ("69", "AL,V:TA,V", 2, -70000, 0.0), ("PHI", "AL:V", 0, -45555, 35.0), ("PHI", "TA:V", 0, 5000, 0.0), ("PHI", "AL:TA,V", 0, -73258.55, -82.3, 0.05), ("PHI", "AL:TA,V", 1, -152570, 90.0), ("PHI",
     "AL:AL,TA,V", 0, -535000, 0.0), ("PHI", "AL:AL,TA,V", 1, -484525, -75.0), ("PHI", "AL:AL,TA,V", 2, 92300, -100.0), ("PHI", "AL,TA:V", 0, 90475, -75.0), ("PHI", "AL,TA:V", 1, 130475, -75.0), ("TAU", "AL:TA:V", 0, 63083.45,
     -136.3, 0.05), ("TAU", "V:TA:V", 0, 6655.5, -3.5), ("TAU", "AL,V:TA:V", 0, -28365, 5), ("TAU", "AL,V:TA:V", 1, 3460, -20), ("TAU", "AL,V:TA:V", 2, -127300, 100), ("TAU", "TA:TA:V", 0, 6000, 0), ("TAU", "AL,TA:TA:V", 0,
     -29730, 10), ("TAU", "AL,TA:TA:V", 1, -88650, 50), ("TAU", "AL,TA:TA:V", 2, 10000, 0), ("TAU", "AL:V:V", 0, 5000, 0), ("TAU", "TA:V:V", 0, 5000, 0), ("TAU", "V:V:V", 0, 5000, 0), ("TAU", "AL:TA,V:V", 0, -167300, 100), ("TAU",
     "AL:TA,V:V", 1, -147300, 100)]
if mode == "published":
    P += [("BCC", "AL,TA,V:VA", o, a - 3 * 578.90066 + 3 * 60000, b - 3 * 26) for o, (a, b) in enumerate(((-751425, 225), (-618725, 325), (-233752.5, 92.5)))]
    P += [("LIQ", "AL,TA,V", o, a, b) for o, (a, b) in enumerate(((-136650, -100), (398536, -297.292), (288711, -92.125)))]
w = csv.writer(sys.stdout)
for p, c, o, a, b, *q in P:
    name, sites, f = PH[p]
    end, al = "," not in c, "AL" in c
    if end and not al:
        a, b, q = max(a, 5000 if p == "SIG" else 10000), 0, []
    ex = f"{f * a:.10g}" + (f"{f * b:+.8g}*T" if b else "") + (f"{f * q[0]:+.8g}*T**2" if q else "")
    if end:
        ex += "".join(f"+{n}*{GH[e]}" for n, e in zip(sites, c.split(":")))
    w.writerow([name, c, "G" if end else "L", o, ex, 1, "24Wan" if al else "estimate (convention)", "adopted", "Al-Ta-V (altav/README.md)"])
