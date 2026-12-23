"""Build measured_points.csv: published melting temperatures of alloys with three
or more of the nine elements (plus the binary edges of the two ternary maps,
which are used only to judge the maps themselves).

The two ternary maps were read from the figures of DMIC Report 183
(AD0407987, 1963; US government report) at 300 dpi. Pixel positions refer to
crops of the page images: page 80, 1600x1450+600+900 (Nb-Ti-Zr) and page 71,
1500x1350+700+850 (Cr-Mo-Nb). Crossings of the isotherms with lines of constant
x or y were found by a pixel scan and assigned to the isotherm labels by eye.
"""
import csv
import os

W = dict(Cr=51.996, Hf=178.49, Mo=95.95, Nb=92.906, Ta=180.948, Ti=47.867,
         V=50.942, W=183.84, Zr=91.224)
ELS = sorted(W)
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []


def add(src, name, x, T, u, quantity, kind, note=""):
    s = sum(x.values())
    r = dict(source=src, alloy=name, kind=kind, quantity=quantity, T_meas_K=round(T, 1), u_K=u, note=note)
    r.update({e: round(x.get(e, 0) / s, 5) for e in ELS})
    rows.append(r)


def wt(d):
    """weight per cent to mole fractions"""
    n = {e: w / W[e] for e, w in d.items()}
    s = sum(n.values())
    return {e: v / s for e, v in n.items()}


def bary(px, py, A, B, C):
    """share of corners A (left), B (right), C (top) for a pixel position"""
    c = (A[1] - py) / (A[1] - C[1])
    b = (px - A[0] - c * (C[0] - A[0])) / (B[0] - A[0])
    return 1 - b - c, b, c


def pretty(x):
    return " ".join(f"{e}{100 * v:.1f}" for e, v in sorted(x.items()) if v > 0)


# --- Nb-Ti-Zr, melting temperatures (Mikheev and Belousov 1961), weight per cent
TZN = ((75, 1345), (1498, 1345), (809, 55))
cols = {
    500: "741 1850 882 1800 928 1780 968 1760 1008 1740 1031 1720 1048 1680 1070 1660 1088 1640 1142 1620 1194 1600 1290 1580",
    700: "330 2150 416 2100 470 2050 532 2000 597 1950 680 1900 758 1850 868 1800 908 1780 931 1760 966 1740 975 1720 "
         "986 1680 1002 1660 1014 1640 1058 1620 1104 1600 1177 1580 1243 1560 1306 1550",
    900: "258 2150 338 2100 408 2050 459 2000 537 1950 606 1900 696 1850 812 1800 870 1780 912 1760 966 1680 984 1660 "
         "1002 1640 1054 1620 1091 1600 1158 1580 1252 1560",
    1100: "726 1800 803 1780 897 1760 1083 1640 1165 1620",
}
for px, s in cols.items():
    v = [int(q) for q in s.split()]
    for py, T in zip(v[::2], v[1::2]):
        ti, zr, nb = bary(px, py, *TZN)
        x = wt(dict(Ti=100 * ti, Zr=100 * zr, Nb=100 * nb))
        add("Nb-Ti-Zr map", pretty(x), x, T + 273.15, "", "melting temperature", "ternary")
edges = [  # (el, el, wt% of the first element: temperature in C)
    ("Nb", "Ti", {82.3: 2150, 70: 2000, 49.7: 1850, 39: 1800, 31: 1780, 23: 1760}),
    ("Nb", "Zr", {75.6: 2000, 70: 1950, 65.5: 1900, 60: 1850, 50: 1800, 45: 1780, 35: 1760}),
    ("Zr", "Ti", {12.5: 1620, 24.6: 1580, 40.3: 1550, 55.7: 1550, 69.2: 1580, 77.9: 1640, 86: 1680}),
]
for a, b, d in edges:
    for w, T in d.items():
        x = wt({a: w, b: 100 - w})
        add("Nb-Ti-Zr map", pretty(x), x, T + 273.15, "", "melting temperature", "binary edge")

# --- Cr-Mo-Nb, liquidus isotherms (Goldschmidt and Brand 1961), atomic per cent
CMN = ((75, 1257), (1422, 1257), (750, 63))
lines = {
    440: "850 2400",
    480: "546 2300 914 2400",
    600: "464 2200 510 2100 572 2000 726 2000 816 2100 890 2200 932 2300 1036 2400",
    720: "426 2000 494 1900 766 1900 856 2000 904 2100 959 2200 1026 2300",
    840: "356 1900 862 1900 912 2000 956 2100 1022 2200 1105 2300",
    940: "350 1800 774 1800 918 1900 961 2000 1018 2100 1094 2200 1195 2300",
    1060: "222 1800 373 1700 733 1700 876 1800 985 1900 1052 2000 1110 2100 1206 2200 1282 2300",
    1160: "160 1800 219 1700 272 1600 331 1600 706 1600 766 1600 851 1700 963 1800 1070 1900 1154 2000 1212 2100 1282 2200 1333 2300",
}
for py, s in lines.items():
    v = [int(q) for q in s.split()]
    for px, T in zip(v[::2], v[1::2]):
        cr, nb, mo = bary(px, py, *CMN)
        x = dict(Cr=cr, Nb=nb, Mo=mo)
        add("Cr-Mo-Nb map", pretty(x), x, T + 273.15, "", "liquidus", "ternary")
edges = [
    ("Mo", "Cr", {83: 2500, 70.8: 2400, 61: 2300, 51.7: 2200, 45: 2100, 35.6: 2000, 26.5: 1900}),
    ("Nb", "Cr", {2.6: 1800, 5.6: 1700, 55: 1600, 60.7: 1700, 73: 1800, 84.9: 1900, 88.9: 2000, 91.5: 2100, 94: 2200, 96: 2300}),
    ("Mo", "Nb", {84: 2500, 50: 2400}),
]
for a, b, d in edges:
    for p, T in d.items():
        x = {a: p / 100, b: 1 - p / 100}
        add("Cr-Mo-Nb map", pretty(x), x, T + 273.15, "", "liquidus", "binary edge")

# --- single alloys
add("Wang 2016", "MoNbTaWZr", dict(Mo=1, Nb=1, Ta=1, W=1, Zr=1), 2686, 10, "liquidus", "single alloy",
    "electrostatic levitation, pyrometer calibrated with W-Re thermocouple")
add("Feuerbacher 2018", "HfNbTiVZr", dict(Hf=1, Nb=1, Ti=1, V=1, Zr=1), 1863.15, 20, "melting temperature",
    "single alloy", "homogenised; ratio pyrometer during induction heating")
F = lambda f: (f - 32) / 1.8 + 273.15
A, B = "DMIC niobium 1963", "DMIC tantalum 1963"
for name, d, f, u, src, note in [
    ("Nb-10Ta-10W (SCb-291)", dict(Nb=80, Ta=10, W=10), 4710, "", A, ""),
    ("Nb-28Ta-10W-1Zr (FS-85)", dict(Nb=61, Ta=28, W=10, Zr=1), 4695, "", A, ""),
    ("Nb-32Ta-1Zr (FS-82)", dict(Nb=67, Ta=32, Zr=1), 4570, "", A, ""),
    ("Nb-10Ti-5Zr (D-36)", dict(Nb=85, Ti=10, Zr=5), 3500, "", A, ""),
    ("Nb-10Ti-10Mo (D-31)", dict(Nb=80, Ti=10, Mo=10), 4100, "", A, "contains 0.1 wt% C"),
    ("Nb-10W-1Zr (D-43)", dict(Nb=89, W=10, Zr=1), 4700, "", A, "given as approximate; contains 0.1 wt% C"),
    ("Nb-5V-5Mo-1Zr (B-66)", dict(Nb=89, V=5, Mo=5, Zr=1), 4300, "", A, ""),
    ("Ta-28.8Nb-7.1V", dict(Ta=64.1, Nb=28.8, V=7.1), 4405, 50, B, ""),
]:
    add(src, name, wt(d), F(f), u, "melting point", "commercial alloy", note)

with open(os.path.join(HERE, "measured_points.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "points")
