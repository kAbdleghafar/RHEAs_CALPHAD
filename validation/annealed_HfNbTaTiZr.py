"""Phases and phase compositions of equiatomic HfNbTaTiZr at 500-1000 C,
for comparison with long-term annealing experiments
(Schuh et al., Acta Mater. 142 (2018) 201; Chen et al., Scripta Mater. 158 (2019) 50)."""
import os, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import calphad_screen as cs

cs._init(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "database", "RHEA6-SGTE.tdb"))
x = {e: 0.2 for e in ["Ti", "Zr", "Nb", "Ta", "Hf"]}
x["Mo"] = cs.X_FLOOR
s = sum(x.values()); x = {k: v / s for k, v in x.items()}
temps = np.arange(700.0, 1501.0, 50.0)          # dense grid so seeds propagate
seeds = {}
res = cs._robust(x, temps, seeds)
els = ["HF", "MO", "NB", "TA", "TI", "ZR"]
print("T_C   phase      frac   " + "  ".join(f"{e:>5s}" for e in els if e != "MO"))
for T, (_, phs) in zip(temps, res):
    for name, f, c, _ in sorted(phs, key=lambda p: -p[1]):
        comp = "  ".join(f"{c[i]:5.2f}" for i, e in enumerate(els) if e != "MO")
        print(f"{T-273.15:5.0f}  {name:9s} {f:5.2f}   {comp}")
