"""
V in TiAl and Ti3Al and Ti in Al8V5, from the DFT-based endmembers of B. Lindahl et al., Calphad 51 (2015) 75-88 (their database AlTiV.TDB, not stored here).   python make_rows.py AlTiV.TDB [ROWS OF THE FITTED CONSTANTS] > rows.csv
Site order there -> here: D0_19 3:1 -> 1:3 (Al first). The terms UN_ASS are zero. V3V of D0_19 and VV of TiAl have no Al: usual estimate or the published value, whichever is higher.
"""
import csv, re, sys
G_TIAL = -4000               # fitted together with fitted.csv
s = open(sys.argv[1]).read()
v = {k: sum(float(q) for q in re.findall(r"[-+]?[\d.]+(?:E[-+]\d+)?", x)) for k, x in re.findall(r"FUNCTION (VV\d+)\s+298\.15\s+([-+.\dE]+);", s)}
v = {**{f"VV{i}": 0.0 for i in range(1, 100)}, **v}
v["VV41"] += G_TIAL
g = lambda a, b: f"{v[a]:.10g}{v[b]:+.10g}*T"
A, T, V = "GHSERAL", "GHSERTI", "GHSERVV"
R = [("ALTI3_D019", "AL:V", "G", 0, f"{g('VV23', 'VV24')}+{A}+3*{V}"), ("ALTI3_D019", "V:AL", "G", 0, f"{g('VV21', 'VV22')}+3*{A}+{V}"),
     ("ALTI3_D019", "TI:V", "G", 0, f"{g('VV27', 'VV28')}+{T}+3*{V}"), ("ALTI3_D019", "V:TI", "G", 0, f"{g('VV25', 'VV26')}+3*{T}+{V}"),
     ("ALTI3_D019", "TI:TI,V", "L", 0, "45000"), ("ALTI3_D019", "V:TI,V", "L", 0, "45000"), ("ALTI3_D019", "TI,V:TI", "L", 0, "5000"), ("ALTI3_D019", "TI,V:V", "L", 0, "5000"),
     *[("ALTI_L10", c, "G", 0, f"{g('VV41', 'VV42')}+{A}+7500+1.7*T+GHSERVV") for c in ("AL:V", "V:AL")], *[("ALTI_L10", c, "G", 0, f"{g('VV45', 'VV46')}+GFCCTI+7500+1.7*T+GHSERVV") for c in ("TI:V", "V:TI")],
     ("ALTI_L10", "V:V", "G", 0, "15000+3.4*T+2*GHSERVV"),
     ("AL8V5_D82", "AL:TI:AL:V", "G", 0, f"{g('VV33', 'VV34')}+9*{A}+2*{T}+2*{V}"), ("AL8V5_D82", "AL:AL:TI:V", "G", 0, f"{g('VV31', 'VV32')}+8*{A}+3*{T}+2*{V}"),
     ("AL8V5_D82", "AL:TI:TI:V", "G", 0, f"{g('VV35', 'VV36')}+6*{A}+5*{T}+2*{V}"), ("AL8V5_D82", "AL:V:TI:V", "G", 0, f"{g('VV39', 'VV40')}+6*{A}+3*{T}+4*{V}"),
     ("AL8V5_D82", "AL:TI:V:V", "G", 0, f"{g('VV37', 'VV38')}+6*{A}+2*{T}+5*{V}")]
w = csv.writer(sys.stdout)
for p, c, t, o, e in R:
    w.writerow([p, c, t, o, e, 1, "15Lin + this work" if (p, "AL" in c) == ("ALTI_L10", True) else "15Lin", "adopted", "Al-Ti-V (altiv/README.md)"])
if len(sys.argv) > 2:
    sys.stdout.write(open(sys.argv[2]).read())
