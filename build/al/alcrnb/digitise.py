"""
Measured points of the isothermal sections of Al-Cr-Nb, read from Figs. 1-3 of C. He, F. Stein, Int. J. Mat. Res. 101 (2010) 1369, doi:10.3139/146.110420 (data: O. Prymak, F. Stein).
Pixel positions in the figure (corners Nb 700,107; Cr 122,1108; Al 1278,1108); reading error about 0.5 at.%.   -> alloys.csv, tielines.csv
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
# alloys: (x, y): measured phase set. LAVES: C14 or C15, where the figure does not decide
ALLOYS = {
    1723: {(491, 567): "BCC LAVES", (459, 692): "BCC LAVES", (700, 508): "BCC SIGMA C14", (763, 617): "SIGMA C14", (933, 694): "SIGMA C14 AL3NB", (320, 858): "BCC C15", (401, 803): "BCC LAVES", (519, 885): "BCC C14"},
    1573: {(491, 567): "BCC LAVES", (459, 692): "A15 C15", (651, 562): "A15 SIGMA C14", (763, 617): "SIGMA C14", (933, 694): "SIGMA C14 AL3NB", (320, 858): "BCC C15", (401, 803): "BCC LAVES", (519, 885): "BCC C14",
           (795, 873): "BCC C14 AL3NB"},
    1423: {(491, 567): "BCC LAVES", (459, 692): "A15 C15", (640, 632): "SIGMA C14", (765, 615): "SIGMA C14", (933, 694): "SIGMA C14 AL3NB", (323, 858): "BCC C15", (401, 803): "BCC LAVES", (519, 885): "BCC C14",
           (795, 873): "BCC C14 AL3NB"},
}
# compositions of the phases in these alloys: alloy -> {phase: (x, y)}. bcc is Nb-rich or Cr-rich according to the alloy
TIES = {
    1723: {(491, 567): {"BCC": (648, 294), "LAVES": (390, 743)}, (459, 692): {"BCC": (664, 316), "LAVES": (436, 740)}, (700, 508): {"BCC": (681, 341), "SIGMA": (740, 447), "LAVES": (481, 748)},
           (763, 617): {"SIGMA": (833, 487), "LAVES": (687, 755)}, (933, 694): {"SIGMA": (908, 546), "LAVES": (851, 758), "AL3NB": (1118, 843)}, (320, 858): {"BCC": (184, 1084), "LAVES": (362, 785)},
           (401, 803): {"BCC": (223, 1071), "LAVES": (404, 787)}, (519, 885): {"BCC": (396, 1070), "LAVES": (579, 797)}},
    1573: {(491, 567): {"BCC": (664, 254), "LAVES": (392, 745)}, (651, 562): {"SIGMA": (770, 446), "LAVES": (485, 747)}, (763, 617): {"SIGMA": (848, 467), "LAVES": (685, 756)},
           (933, 694): {"SIGMA": (899, 500), "LAVES": (849, 758), "AL3NB": (1118, 848)}, (320, 858): {"BCC": (175, 1092), "LAVES": (368, 785)}, (401, 803): {"BCC": (212, 1090), "LAVES": (415, 780)},
           (519, 885): {"BCC": (364, 1088), "LAVES": (593, 785)}, (795, 873): {"BCC": (510, 1091), "LAVES": (782, 781), "AL3NB": (1118, 848)}},
    1423: {(491, 567): {"BCC": (677, 224), "LAVES": (390, 752)}, (640, 632): {"SIGMA": (816, 471), "LAVES": (500, 765)}, (765, 615): {"SIGMA": (833, 494), "LAVES": (682, 755)},
           (933, 694): {"SIGMA": (896, 484), "LAVES": (845, 757), "AL3NB": (1118, 848)}, (323, 858): {"BCC": (187, 1083), "LAVES": (379, 786)}, (401, 803): {"BCC": (218, 1086), "LAVES": (428, 775)},
           (519, 885): {"BCC": (339, 1090), "LAVES": (601, 786)}, (795, 873): {"BCC": (511, 1090), "LAVES": (784, 777), "AL3NB": (1118, 848)}},
}


def comp(p):
    nb = (1108 - p[1]) / 1001
    al = (p[0] - 122) / 1156 - nb / 2
    return [round(100 * q, 1) for q in (al, 1 - nb - al, nb)]


with open(os.path.join(HERE, "alloys.csv"), "w", newline="") as f, open(os.path.join(HERE, "tielines.csv"), "w", newline="") as g:
    a, t = csv.writer(f), csv.writer(g)
    a.writerow(["alloy", "T_K", "Al", "Cr", "Nb", "phases"])
    t.writerow(["alloy", "T_K", "phase", "Al", "Cr", "Nb"])
    for T, d in ALLOYS.items():
        for i, (p, ph) in enumerate(d.items(), 1):
            a.writerow([f"{T}-{i}", T, *comp(p), ph])
            for q, xy in TIES[T].get(p, {}).items():
                t.writerow([f"{T}-{i}", T, q, *comp(xy)])
