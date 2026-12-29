"""
Ternary parameters of Al-Nb-Ta (Wu et al., Calphad 94 (2026) 102987, Table 4) as rows of ../al_ternary_parameters.csv.   python make_rows.py all|compounds|source > rows.csv
Site order of the paper -> here: A15 (0.75)(0.25) -> 1:3; sigma (0.533)(0.333)(0.134) -> 10:4:16; phi (0.8837)(1.1163) -> 38:48; Al3M 3:1.
bcc: the paper has L0(Al,Ta) = -578.9, RHEA10 -60000+26*T; 3*(difference) goes to all three ternary orders (../alcrnb/README.md). source: the paper's own Al-Ta, without this correction.
"""
import csv
import sys

mode = sys.argv[1]
SRC = "26Wu" if mode == "source" else "26Wu + this work"
G = {"A": "GHSERAL", "N": "GHSERNB", "T": "GHSERTA"}
EL = {"A": "AL", "N": "NB", "T": "TA"}
PH = {"A15": ("ALM3_A15", (1, 3), (1, 0), 4), "SIG": ("SIGMA_D8B", (10, 4, 16), (1, 2, 0), 30), "PHI": ("AL38TA48", (38, 48), (0, 1), 43), "D022": ("AL3M_D022", (3, 1), (0, 1), 1)}
# phase, constituents in the order of the paper, order, a, b (J per formula of the paper)
P = [("A15", "T:A", 0, -5692.6, 0), ("A15", "A:T", 0, -30875.3, 11.2), ("A15", "NT:A", 0, -18365, 5), ("A15", "N:AT", 0, -8877, 2), ("A15", "N:AT", 1, -3000, 0),
     ("PHI", "A:N", 0, -3708.1, 1.3), ("PHI", "N:A", 0, -3573.5, 2), ("PHI", "A:NT", 0, -74870.95, 20.15),
     ("D022", "A:NT", 0, -25000, 0), ("D022", "A:NT", 1, 10000, 0), ("D022", "A:NT", 2, 22165, -5),
     ("SIG", "A:N:T", 0, -3373.4, 0), ("SIG", "A:T:N", 0, -14981.4, 0), ("SIG", "N:A:T", 0, -19875.9, 3.5), ("SIG", "T:A:N", 0, -17875.9, 7),
     ("SIG", "N:A:NT", 0, -13000, 0), ("SIG", "N:A:NT", 1, -3000, 0), ("SIG", "N:A:NT", 2, -6000, 0), ("SIG", "T:N:AN", 0, -12000, 0), ("SIG", "T:N:AN", 1, -8000, 0), ("SIG", "T:N:AN", 2, -9000, 0),
     ("SIG", "T:AN:T", 0, -8000, 0), ("SIG", "NT:A:T", 0, -9851, 0), ("SIG", "NT:A:T", 1, 752, 0), ("SIG", "NT:A:T", 2, -5000, 0), ("SIG", "T:A:NT", 0, -3800, 0)]
# sigma: (1 - S_MEAN)*published + S_MEAN*(site-weighted mean of the endmembers with one metal, J per 30 atoms, as in 1.0.2). ../next_ternaries/README.md: the 42 alloys allow 0 to 0.75, DFT gives 0.98
S_MEAN = 0 if mode == "source" else 0.75
MEAN = {"AL:TA:NB": (-800388, 82.6866), "AL:NB:TA": (-696177, 89.6364), "NB:TA:AL": (660803.571, -57.40714), "TA:NB:AL": (264321.429, -22.96286)}
METAL = [("A15", c, 0, 5000, 0) for c in ("N:T", "T:N", "T:T")]
w = csv.writer(sys.stdout)
for p, c, o, a, b in P + METAL:
    if mode == "compounds" and p not in ("A15", "PHI") or p == "SIG" and "A" not in c:
        continue
    if p == "SIG" and c == "T:N:AN":                        # Al on the site of 4 atoms, where RHEA10 has none
        continue
    name, sites, perm, f = PH[p]
    q = [c.split(":")[i] for i in perm]
    a, b = f * a, f * b
    if p == "SIG":
        m = MEAN[":".join(EL[e] for e in q)] if all(len(e) == 1 for e in q) else (0, 0)
        a, b = ((1 - S_MEAN) * u + S_MEAN * w for u, w in zip((a, b), m))
    ex = f"{a:.10g}{b:+.10g}*T" if b else f"{a:.10g}"
    if all(len(s) == 1 for s in q):
        ex += "".join(f"+{n}*{G[s]}" for n, s in zip(sites, q))
    w.writerow([name, ":".join(",".join(EL[e] for e in sorted(s)) for s in q), "G" if all(len(s) == 1 for s in q) else "L", o, ex, 1, SRC if "A" in c else "estimate (convention)", "adopted", "Al-Nb-Ta (alnbta/README.md)"])
if mode != "compounds":
    for o in range(3):
        w.writerow(["BCC_A2", "AL,NB,TA:VA", "L", o, "-73185.149+18.213*T" + ("" if mode == "source" else "+3*(-578.90066+60000-26*T)"), 1, SRC, "adopted", "Al-Nb-Ta (alnbta/README.md)"])
