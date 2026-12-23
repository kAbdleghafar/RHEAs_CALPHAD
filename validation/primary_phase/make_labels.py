"""Observed primary phase of arc-melted Cr-Nb-Ta and Cr-Nb-V alloys (writes labels.csv).

Cr-Nb-Ta: Silveira et al., J. Mater. Sci. 61 (2026) 31168, Table 3, Fig. 3 and text.
Cr-Nb-V:  Luiz et al., J. Phase Equilib. Diffus. 47 (2026) 1, Table 3, Fig. 3 and text.
Compositions are nominal (at.%). primary: bcc, Laves, or eutectic (bcc and Laves solidify together,
no primary phase seen). type: Laves type of the primary phase; U is the unidentified ternary phase of
Cr-Nb-V, "most plausibly" C14 or C36 according to the authors. single_bcc: only bcc seen as cast.
"""
import csv
import os

TA = """1 86 10 4 bcc - 0|2 86 6 8 eutectic C14 0|3 66 25 9 Laves C14 0|4 66 17 17 Laves C14 0|5 66 9 25 Laves C14 0
6 50 42 8 eutectic C14 0|7 50 27 23 Laves C14 0|8 50 13 37 eutectic C14 0|9 73 24 3 Laves C14 0|10 60 37 3 Laves C14 0
11 48 0 52 eutectic C14 0|12 88 0 12 eutectic C14 0|13 52.4 47.6 0 eutectic C15 0|14 74.8 25.2 0 Laves C15 0
15 82 16 2 eutectic C14 0|16 50 48 2 eutectic C14 0|17 55 41 4 Laves C14 0|18 80 16 4 Laves C14 0|19 67 30 3 Laves C14 0"""
V = """1 69.8 20.2 10.0 bcc - 0|2 57.9 22.3 19.8 bcc - 0|3 39.8 20.2 39.9 bcc - 1|4 45.9 44.6 9.5 Laves C15 0
5 12.8 81.3 5.9 bcc - 1|6 14.9 70.1 15.0 bcc - 1|7 39.8 33.4 26.8 Laves U 0|8 52.8 37.4 9.8 Laves C15 0
9 53.3 38.6 8.1 Laves C15 0|10 54.9 36.1 8.8 Laves C15 0|11 64.8 25.3 9.9 eutectic C15 0|12 44.5 34.1 21.4 Laves C15 0
13 34.5 33.3 32.2 Laves U 0|14 43.9 47.3 8.8 eutectic C15 0|15 31.7 33.7 34.6 Laves U 0|16 26.5 33.7 39.8 bcc - 1
17 43.9 28.6 27.5 bcc - 0|18 40.8 37.4 21.8 bcc - 0|19 49.8 36.4 13.8 Laves C15 0|20 37.8 46.3 15.3 bcc - 0
21 74.8 25.2 0 Laves C15 0|22 52.4 47.6 0 eutectic C15 0|23 55.7 44.3 0 Laves C15 0|24 83.6 16.4 0 bcc - 0
25 11.9 33.4 54.7 bcc - 1|26 31.2 42.5 26.3 bcc - 1|27 38.7 37.2 24.1 bcc - 0"""
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "labels.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("system alloy Cr Nb Ta V primary type single_bcc".split())
    for system, block in (("Cr-Nb-Ta", TA), ("Cr-Nb-V", V)):
        for r in block.replace("\n", "|").split("|"):
            n, cr, nb, x, p, t, s = r.split()
            w.writerow([system, n, cr, nb] + ([x, 0] if system.endswith("Ta") else [0, x]) + [p, t, s])
