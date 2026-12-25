"""
Measured phase sets of the ternary Al systems: right without the ternary terms, with version 11, and with the authors' own database.

    python summary.py        reads the stored results of this folder and of its neighbours, writes summary.csv

noternary_* : version 11 built with RHEA10_NO_TERNARY=1 (no row of al_ternary_parameters.csv; the B2 terms of b2_parameters.csv stay; phases without any parameter left out)
"""
import csv, os, re
H = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(H, *a); txt = lambda *a: open(P(*a)).read()
def flags(s):                                   # lines that start with 0/1
    f = [l[0] for l in s.splitlines() if re.match(r"[01] ", l)]; return f.count("1"), len(f)
def last(s, pat): return tuple(map(int, re.findall(pat, s)[-1]))
def ann(f, system):
    q = [r for r in csv.DictReader(open(P(f))) if r["system"] == system]; return sum(int(r["right"]) for r in q), len(q)
S, C = r"same phases in (\d+) of (\d+)", r"phases right: (\d+) of (\d+)"
rows = [
 ("Al-Cr-Nb", last(txt("noternary_alcrnb.txt"), C), last(txt("..", "alcrnb", "result_rhea10.txt"), C), last(txt("..", "alcrnb", "result_paper.txt"), C), "He2010", "none (terms converted to the other Al-Cr binary)"),
 ("Al-V-Zr", flags(txt("noternary_alvzr.txt")), flags(txt("..", "alvzr_almozr", "v11_alvzr.txt")), None, "Giesselmann2025", "one C14 and one C15 term"),
 ("Al-Nb-Zr", flags(txt("noternary_alnbzr.txt")), flags(txt("v11_alnbzr.txt")), flags(txt("..", "alnbzr_altizr", "source_nb.txt")), "Ye2026", "two terms of the D8_8 phase"),
 ("Al-Mo-Zr", flags(txt("noternary_almozr.txt")), flags(txt("..", "alvzr_almozr", "v11_almozr.txt")), flags(txt("..", "alvzr_almozr", "chen_own_database.txt")), "Chen2026", "four constants of the compounds"),
 ("Al-Nb-Ti", ann("noternary_annealed.csv", "Al-Nb-Ti"), ann("v11_annealed.csv", "Al-Nb-Ti"), None, "Witusiewicz2009", "bcc and B2 terms, to ordering temperatures"),
 ("Al-Ta-Ti", last(txt("noternary_altati.txt"), S), last(txt("v11_altati.txt"), S), last(txt("..", "almoti_altati", "measured_ta_authors.txt"), S), "Witusiewicz2011", "none"),
 ("Al-Ti-Zr", flags(txt("noternary_altizr.txt")), flags(txt("v11_altizr.txt")), flags(txt("..", "alnbzr_altizr", "source_ti.txt")), "Wang2020AlTiZr", "terms of bcc, liquid and C14"),
 ("Al-Mo-Ti", last(txt("noternary_almoti.txt"), S), last(txt("v11_almoti.txt"), S), last(txt("..", "almoti_altati", "measured_mo_authors.txt"), S), "Witusiewicz2018", "none"),
 ("Al-Cr-Ti", ann("noternary_annealed.csv", "Al-Cr-Ti"), ann("v11_annealed.csv", "Al-Cr-Ti"), None, "Witusiewicz2015", "none"),
]
with open(P("summary.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("system states without_ternary version11 authors_database source fitted_here".split())
    for s, a, b, c, src, fit in rows:
        assert a[1] == b[1], (s, a, b)
        w.writerow([s, b[1], a[0], b[0], "" if c is None else f"{c[0]} of {c[1]}", src, fit]); print(f"{s:9s} {b[1]:3d} states: without {a[0]:2d}, version 11 {b[0]:2d}, authors {c}")
    print("sum", sum(r[2][1] for r in rows), sum(r[1][0] for r in rows), sum(r[2][0] for r in rows))
