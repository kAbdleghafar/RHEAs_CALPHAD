"""
Al-Nb-Ti parameters of Witusiewicz et al., J. Alloys Compd. 472 (2009) 133-161, Appendix A, that were left out of ../al_ternary_parameters.csv up to version 7: Nb in gamma-TiAl (L1_0), Al2Ti, Al5Ti2, Al5Ti3, Al3Ti (low temperature)
and two terms of Al3M (D0_22). Values as printed, read from the page images. GFCCNB = GHSERNB + 13500 + 1.7 T.
    python make_rows_gamma.py [write]       prints the rows; "write" appends the missing ones to ../al_ternary_parameters.csv
"""
import csv, os, sys
F = "(GHSERNB+13500+1.7*T)"
A, N, TI = "GHSERAL", "GHSERNB", "GHSERTI"
rows = []
def add(ph, c, typ, o, v): rows.append([ph, c, typ, o, v, 1, "09Wit", "adopted", "left out up to version 7"])
def both(c, typ, o, v):                                   # L1_0: both sublattices are equivalent
    a, b = c.split(":"); add("ALTI_L10", c, typ, o, v)
    if a != b: add("ALTI_L10", f"{b}:{a}", typ, o, v)
both("NB:NB", "G", 0, f"2*{F}")
both("TI:NB", "G", 0, f"{N}+{TI}+500")
both("AL:NB", "G", 0, f"{A}+{N}-45865-0.77*T")
both("AL,TI:NB", "L", 0, "85251-69.277*T")
both("NB,TI:AL", "L", 0, "-38768+14.647*T")
both("AL,NB,TI:AL", "L", 0, "-250887")
both("AL,NB,TI:AL", "L", 1, "-290000+38.399*T")
both("AL,NB,TI:AL", "L", 2, "-177314+98.024*T")
add("AL3M_D022", "AL,TI:NB", "L", 0, "-50000"); add("AL3M_D022", "AL:NB,TI", "L", 0, "-5000")
for c, v in (("AL:NB", f"3*{A}+{N}"), ("NB:AL", f"20000+{A}+3*{N}"), ("NB:NB", f"80000+4*{N}"), ("TI:NB", f"20000+3*{TI}+{N}"), ("NB:TI", f"20000+3*{N}+{TI}")): add("AL3TI_LT", c, "G", 0, v)
for c, v in (("AL:NB", f"2*{A}+{N}-37000"), ("NB:AL", f"{A}+2*{N}"), ("NB:NB", f"3*{N}+26000"), ("TI:NB", f"300+{N}+2*{TI}"), ("NB:TI", f"26000+2*{N}+{TI}")): add("AL2TI", c, "G", 0, v)
add("AL2TI", "AL:NB,TI", "L", 0, "-103385+33.784*T")
for c, v in (("AL:NB", f"5*{A}+2*{F}"), ("NB:AL", f"2*{A}+5*{F}"), ("NB:NB", f"35000+7*{F}"), ("TI:NB", f"2*{F}+5*GFCCTI"), ("NB:TI", f"5*{F}+2*GFCCTI")): add("AL5TI2", c, "G", 0, v)
add("AL5TI2", "AL:NB,TI", "L", 0, "-408974+38*T"); add("AL5TI2", "AL:NB,TI", "L", 1, "-124000")
add("AL5TI3", "AL:NB", "G", 0, f"5000+5*{A}+3*{N}")
if __name__ == "__main__":
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "al_ternary_parameters.csv")
    old = {(r["phase"], r["constituents"], r["type"], r["order"]) for r in csv.DictReader(open(p))}
    new = [r for r in rows if (r[0], r[1], r[2], str(r[3])) not in old]
    print(len(rows), "rows,", len(new), "new")
    if sys.argv[1:] == ["write"]:
        with open(p, "a", newline="") as f: csv.writer(f, lineterminator="\n").writerows(new)
    else:
        for r in new: print(r)
