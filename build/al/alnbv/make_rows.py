"""
Ternary parameters of Al-Nb-V (dos Santos et al., Calphad 74 (2021) 102321, Table 3, column "Al-V - Kroupa et al.") as rows of ../al_ternary_parameters.csv.   python make_rows.py published|shift|compounds > rows.csv
Kroupa 2017 is the Al-V of RHEA10. J per mole of atoms in the paper; A15 0.25:0.75 -> 1:3, sigma 0.3333:0.1333:0.5333 -> 10:4:16, Al3M 0.75:0.25 -> 3:1.
Printing errors of Table 3, read by the model of the text: the lines of sigma are headed Nb3Al; L0(Al:Nb,V) of A15 is printed twice, the second is taken as L0(Al,Nb:V).
shift: RHEA10 has another AlV3 in A15 (18Ber, -16730+T; paper -12450): L0(Al:Nb,V) is raised by 2*(difference), so that the half-filled cell keeps its energy (as for the Laves phases). compounds: without bcc and liquid.
"""
import csv
import sys

mode = sys.argv[1]
SRC = "21San + this work"
S2 = (2 * (-12450 + 16730), -2.0) if mode != "published" else (0, 0)
GH = {"AL": "GHSERAL", "NB": "GHSERNB", "V": "GHSERVV"}
P = [("ALM3_A15", (1, 3), "AL:NB,V", 0, -7622 + S2[0], -1.272 + S2[1]), ("ALM3_A15", (1, 3), "AL:NB,V", 1, -5899, 0), ("ALM3_A15", (1, 3), "AL,NB:V", 0, -27576, 2.438),
     ("SIGMA_D8B", (10, 4, 16), "AL:NB:V", 0, -20400, 3.602), ("SIGMA_D8B", (10, 4, 16), "V:NB:AL", 0, -14420, 0), ("SIGMA_D8B", (10, 4, 16), "V:NB:NB", 0, 5000, 0), ("SIGMA_D8B", (10, 4, 16), "V:NB:V", 0, 5000, 0),
     ("SIGMA_D8B", (10, 4, 16), "AL:NB:NB,V", 0, -1088, -9.376), ("SIGMA_D8B", (10, 4, 16), "AL,V:NB:NB", 0, -13798, 0), ("SIGMA_D8B", (10, 4, 16), "AL:NB:AL,NB,V", 0, -200273, 122),
     ("AL3M_D022", (3, 1), "AL:NB,V", 0, -6377, 3.193), ("AL3M_D022", (3, 1), "AL:NB,V", 1, 7000, -0.18)]
if mode != "compounds":
    P += [("BCC_A2", (1,), "AL,NB,V:VA", o, a, b) for o, (a, b) in enumerate(((21567, 55.185), (-76249, 0), (-307794, 48.854)))]
    P += [("LIQUID", (1,), "AL,NB,V", o, a, b) for o, (a, b) in enumerate(((-237966, 80.684), (399994, -275.728), (228276, -42.542)))]
w = csv.writer(sys.stdout)
for p, sites, c, o, a, b in P:
    f = sum(sites); ex = f"{f * a:.10g}" + (f"{f * b:+.10g}*T" if b else ""); end = "," not in c
    if end:
        ex += "".join(f"+{n}*{GH[e]}" for n, e in zip(sites, c.split(":")))
    w.writerow([p, c, "G" if end else "L", o, ex, 1, SRC if "AL" in c else "estimate (convention)", "adopted", "Al-Nb-V (alnbv/README.md)"])
