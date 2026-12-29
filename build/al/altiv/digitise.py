"""
Measured boundaries of the one-phase fields of Al-Ti-V (Ahmed & Flower, black symbols; Maeda, green), read from Fig. 10 of Lindahl et al., Calphad 51 (2015) 75, page 10 at 600 dpi. Writes boundaries.csv (about 1 at.%).
Each point gives two states: 4 at.% inside the field (one phase) and 4 at.% outside (more than one phase). Inside is towards V for bcc, towards AlTi, Ti3Al and Al8V5 for these compounds, towards the Al-Ti edge for hcp.
"""
import csv, os
import numpy as np
AX = {1073: (45, 1311, 1152, 56), 1173: (41, 1306, 1146, 50), 1473: (43, 1309, 1146, 52)}         # x of Al and Ti, y of V = 0 and 1
B = {(1073, "BCC"): [(408, 557), (461, 536), (538, 567), (559, 590), (664, 726), (701, 772), (725, 834), (763, 956), (790, 949), (844, 844), (978, 873), (1008, 901), (1035, 936), (1057, 947), (1073, 972), (1099, 994), (1144, 1020), (1184, 1039)],
     (1173, "BCC"): [(400, 558), (450, 574), (532, 604), (567, 654), (652, 789), (680, 837), (713, 867), (729, 918), (757, 964), (799, 947), (878, 915), (966, 925), (992, 941), (1022, 977), (1037, 1008), (1067, 1041), (1101, 1059), (1147, 1073)],
     (1473, "BCC"): [(378, 618), (427, 673), (501, 743), (582, 817), (590, 833), (703, 978), (757, 1049), (804, 1090), (818, 1102)],
     (1073, "ALTI"): [(384, 919), (416, 924), (476, 963), (573, 1010), (590, 1018), (636, 1043), (654, 1058), (673, 1079), (688, 1107)],
     (1173, "ALTI"): [(375, 909), (416, 919), (475, 961), (566, 1005), (591, 1011), (643, 1038), (656, 1078), (674, 1071), (685, 1122)],
     (1473, "ALTI"): [(383, 910), (413, 917), (478, 958), (560, 1005), (573, 1013), (642, 1077), (676, 1119)],
     (1073, "ALTI3"): [(820, 1062), (835, 1086), (847, 1109), (864, 1046), (922, 1051), (965, 1076), (978, 1092), (1003, 1110)],
     (1173, "ALTI3"): [(790, 1058), (815, 1089), (825, 1110), (858, 1052), (920, 1058), (938, 1053), (955, 1083), (980, 1088), (1006, 1116)],
     (1073, "HCP"): [(1104, 1117), (1127, 1115), (1157, 1118), (1207, 1123)], (1173, "HCP"): [(1074, 1117), (1093, 1116), (1134, 1122)],
     (1473, "AL8V5"): [(315, 747), (363, 770), (412, 787)]}
AIM = {"BCC": (0, 0, 1), "ALTI": (.5, .5, 0), "ALTI3": (.27, .73, 0), "AL8V5": (8 / 13, 0, 5 / 13)}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "boundaries.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("id T_K phase Al Ti V in_Al in_Ti in_V out_Al out_Ti out_V".split()); n = 0
    for (T, p), pts in B.items():
        a, b, y0, y1 = AX[T]
        for x, y in pts:
            va = (y0 - y) / (y0 - y1); ti = (x - a) / (b - a) - va / 2; c = np.array([1 - ti - va, ti, va])
            t = np.array(AIM[p]) if p in AIM else np.array([c[0], c[1], 0]) / (c[0] + c[1])
            u = (t - c) / np.abs(t - c).max(); i = c + u * min(.04, np.abs(t - c).max() * .9); o = c - .04 * u; o = np.clip(o, 0, 1); o /= o.sum(); n += 1
            w.writerow([n, T, p, *(f"{100 * z:.1f}" for z in (*c, *i, *o))])
