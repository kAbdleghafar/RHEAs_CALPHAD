"""python after.py -> after.txt : HfNbTaTiZr solvus with the new Hf-Nb (HfNb-02Gho), and with the room the other data leave"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from bcc import HERE, Bcc
from hfnb_choice import bcc_add
E = ["HF", "NB", "TA", "TI", "ZR"]
G = bcc_add("02Gho")
t = lambda *k: (tuple(k), 0)
out = open(os.path.join(HERE, "after.txt"), "w")
for n, d in (("Hf-Nb 02Gho", {}), ("+ Hf-Ta L0 -1 kJ/mol (Krug's gap within its error)", {t("HF", "TA"): -1}), ("+ Nb-Ti-Zr L0 -20", {t("NB", "TI", "ZR"): -20}),
             ("+ Ta-Ti-Zr L0 -5", {t("TA", "TI", "ZR"): -5}), ("+ all three", {t("HF", "TA"): -1, t("NB", "TI", "ZR"): -20, t("TA", "TI", "ZR"): -5})):
    b = Bcc(E, {**G, **{k: (1000 * v, 0) for k, v in d.items()}})
    s, y = b.second([1] * 5, 1173)
    l = f"{n}: {b.solvus([1] * 5):.0f} K; driving force for a second bcc at 1173 K {-s:.0f} J/mol"
    print(l); print(l, file=out)
