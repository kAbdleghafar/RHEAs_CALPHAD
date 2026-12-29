"""
Measured Al-Nb-V tie-lines and tie-triangles read from Fig. 2 (a-c, version "Kroupa") of dos Santos et al., Calphad 74 (2021) 102321, page 5 drawn at 600 dpi. Writes tielines.csv.
Pixel positions of the symbols, read by eye: about 1 at.% (the V-rich symbols of Wang 2019 up to 2). The symbols are measurements of Jiao 2005, Wang 2019 and dos Santos 2020; where several lines start at one point, its position is shared.
The alloy composition is not given: the middle of the tie-line or triangle is calculated.
"""
import csv, os
AX = {1273: (811, 1090, 368, 118), 1373: (53, 838, 805, 103), 1473: (51, 817, 801, 101)}          # x at V = 0 and 1, y at Nb = 0 and 1
M11, M12 = (155, 633), (150, 633)
D = {1273: [("Santos", "AL3M", (846, 306), "SIGMA", (923, 271), "BCC", (972, 335))],
 1373: [("Jiao", "A15", (414, 287), "BCC", (451, 236)), ("Jiao", "A15", (446, 343), "BCC", (489, 308)), ("Jiao", "A15", (449, 350), "BCC", (505, 336)), ("Jiao", "A15", (465, 420), "BCC", (531, 426)),
        ("Wang", "SIGMA", (348, 350), "A15", (381, 291)), *[("Wang", "AL3M", M11, "SIGMA", p) for p in ((318, 405), (330, 437), (345, 453), (361, 509), (373, 535), (385, 537))],
        ("Wang", "AL3M", (149, 637), "SIGMA", (394, 541), "BCC", (483, 687)), ("Wang", "AL3M", (157, 645), "BCC", (481, 715)), ("Wang", "AL3M", (157, 645), "BCC", (491, 721)),
        ("Wang", "AL3M", (183, 700), "BCC", (487, 775)), ("Wang", "AL3M", (204, 728), "BCC", (485, 792)), ("Wang", "AL3M", (204, 742), "AL8V5", (345, 803)), ("Wang", "AL3M", (211, 754), "AL8V5", (345, 803)),
        ("Wang", "AL3M", (199, 731), "AL8V5", (356, 800), "BCC", (482, 802))],
 1473: [("Santos", "A15", (428, 362), "BCC", (511, 372)), ("Santos", "SIGMA", (413, 445), "BCC", (546, 545)), ("Santos", "SIGMA", (416, 503), "BCC", (520, 630)), ("Santos", "SIGMA", (388, 520), "BCC", (478, 660)),
        ("Santos", "SIGMA", (421, 437), "A15", (449, 432), "BCC", (556, 524)), ("Santos", "AL3M", (148, 630), "SIGMA", (362, 533), "BCC", (423, 650)), ("Santos", "AL3M", (208, 729), "AL8V5", (343, 797)),
        ("Santos", "AL3M", M12, "SIGMA", (304, 401)), ("Santos", "AL3M", M12, "SIGMA", (367, 536)), ("Santos", "AL3M", M12, "BCC", (467, 710)),
        ("Wang", "SIGMA", (333, 340), "A15", (365, 289)), ("Wang", "SIGMA", (352, 370), "A15", (391, 326)), *[("Wang", "AL3M", M12, "SIGMA", p) for p in ((310, 405), (320, 436), (326, 459))],
        ("Wang", "AL3M", M12, "BCC", (461, 706)), ("Wang", "AL3M", (176, 684), "BCC", (467, 771)), ("Wang", "AL3M", (176, 684), "BCC", (470, 780)), ("Wang", "AL3M", (202, 739), "AL8V5", (335, 799)),
        ("Wang", "AL3M", (220, 758), "AL8V5", (335, 799)), ("Wang", "AL3M", M12, "SIGMA", (370, 533), "BCC", (458, 648)), ("Wang", "AL3M", (196, 723), "AL8V5", (353, 793), "BCC", (464, 795))]}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tielines.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("id T_K source Al Nb V phase p_Al p_Nb p_V".split()); n = 0
    for T, rows in D.items():
        x0, x1, y0, y1 = AX[T]
        for s, *q in rows:
            n += 1; ph = []
            for p, (x, y) in zip(q[::2], q[1::2]):
                nb = max(0, (y0 - y) / (y0 - y1)); va = max(0, (x - x0) / (x1 - x0) - nb / 2); ph.append((p, [100 * (1 - nb - va), 100 * nb, 100 * va]))
            m = [sum(c[i] for _, c in ph) / len(ph) for i in range(3)]
            for p, c in ph: w.writerow([n, T, s, *(f"{z:.1f}" for z in m), p, *(f"{z:.1f}" for z in c)])
