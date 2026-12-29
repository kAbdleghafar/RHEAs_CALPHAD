"""
Measured Al-Mo-Nb equilibria read from Fig. 1 of Oh & Lee, Calphad 92 (2026) 102919 (page 4, embedded picture enlarged twice). Writes tielines.csv.
1273 and 1473 K: tie-lines and tie-triangles of Wu et al., J. Alloys Compd. 960 (2023) 170931, corrected by Oh & Lee after contact with its authors; read by eye, about 1 at.%. The middle is calculated.
1873 and 2073 K: alloys of Hashimoto & Hanamura, Mater. Trans. JIM 40 (1999) 152; only the phases are given, so the phase composition is nan.
Left out: equilibria in which every phase has more than 50 at.% Al (not relevant here, and Oh & Lee report contradictions between the sources), and the alloy without Al.
Several lines end at nearly the same Al3Nb point; their partner was followed along the line.
"""
import csv, os
AX = {1273: (147, 1727, 1496, 130, 0, 1), 1473: (101, 1680, 1496, 130, 0, 1), 1873: (121, 1742, 1687, 284, .3, .7), 2073: (111, 1731, 1690, 287, .3, .7)}   # x at the left and right corner, y at the bottom and top, Nb at the left corner, height
B, A, S, D = "BCC", "A15", "SIGMA", "AL3M"
P = {1273: [(B, (485, 1348), A, (622, 1208)), (B, (821, 1355), A, (937, 1197)), (B, (1426, 1352), A, (1427, 1227)), (B, (1458, 1366), A, (1462, 1240)), (B, (1537, 1368), A, (1484, 1260)),
            (A, (1047, 1197), S, (1117, 1079)), (A, (1206, 1193), S, (1237, 1068)), (A, (1492, 1200), S, (1459, 1128)),
            (A, (645, 1187), D, (1013, 545)), (A, (646, 1203), D, (1050, 525)), (A, (504, 1116), D, (984, 551)), (A, (518, 1145), D, (1050, 525)),
            (S, (1158, 1010), D, (1085, 525)), (S, (1219, 1006), D, (1145, 525)), (S, (1368, 1040), D, (1145, 525)), (S, (1432, 1025), D, (1145, 525)),
            (A, (812, 1140), S, (1158, 985), D, (1025, 515)), (A, (436, 1112), "AL8MO3", (757, 528), "AL3MO", (911, 527))],
     1473: [(B, (274, 1396), A, (554, 1212)), (B, (807, 1425), A, (1010, 1265)), (B, (1312, 1392), A, (1278, 1257)), (B, (1433, 1397), A, (1437, 1277)), (B, (1506, 1385), A, (1472, 1258)), (B, (1561, 1391), A, (1533, 1283)),
            (A, (1021, 1201), S, (1080, 1075)), (A, (1141, 1190), S, (1169, 1099)), (A, (1446, 1215), S, (1385, 1110)),
            (S, (1089, 1052), D, (1082, 515)), (S, (1089, 1058), D, (1077, 530)), (S, (1206, 1059), D, (1082, 515)), (S, (1332, 1040), D, (1107, 523)),
            (A, (619, 1175), D, (1080, 530)), (A, (530, 1211), D, (1080, 520)), (A, (390, 1195), D, (1041, 537)),
            (A, (377, 1187), "AL8MO3", (697, 537), "AL3MO", (875, 505)), (A, (386, 1216), "AL3MO", (875, 505), D, (1055, 505))]}
Q = {1873: [(B, (584, 1490)), (B, (1000, 1355)), (A, (598, 1216)), (A, (592, 1304)), (A, (904, 1228)), (B + "+" + A, (925, 1235)), (B + "+" + A, (1365, 1207)), (B + "+" + A, (1490, 1268)),
            (A + "+" + S, (866, 1134)), (A + "+" + S, (1306, 1110)), (A + "+" + S, (1338, 1164))],
     2073: [(B, (573, 1494)), (A, (588, 1220)), (A, (893, 1231)), (A, (1326, 1167)), (A, (1354, 1216)), (B + "+" + A, (581, 1300)), (B + "+" + A, (917, 1238)), (B + "+" + A, (990, 1353)), (B + "+" + A, (1477, 1270)),
            (A + "+" + S, (856, 1137)), (A + "+" + S, (1294, 1113))]}


def comp(T, x, y):
    x0, x1, y0, y1, n0, h = AX[T]
    al = h * (y0 - y) / (y0 - y1)
    nb = max(0, n0 + h * (x - x0) / (x1 - x0) - al / 2)
    return [100 * al, 100 * max(0, 1 - al - nb), 100 * nb]


with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tielines.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("id T_K source Al Mo Nb phase p_Al p_Mo p_Nb".split()); n = 0
    for T, rows in P.items():
        for q in rows:
            n += 1; ph = [(p, comp(T, *xy)) for p, xy in zip(q[::2], q[1::2])]
            m = [sum(c[i] for _, c in ph) / len(ph) for i in range(3)]
            for p, c in ph: w.writerow([n, T, "Wu 2023", *(f"{z:.1f}" for z in m), p, *(f"{z:.1f}" for z in c)])
    for T, rows in Q.items():
        for p, xy in rows:
            n += 1
            for z in p.split("+"): w.writerow([n, T, "Hashimoto 1999", *(f"{q:.1f}" for q in comp(T, *xy)), z, "nan", "nan", "nan"])
