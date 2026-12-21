"""V-Zr binary: RHEA9 (Servant 2005) against Cui 2016, invariant temperatures and bcc solubilities."""
import warnings
import numpy as np
from pycalphad import Database, equilibrium, variables as v
import models
from score_tielines import phases
warnings.filterwarnings("ignore")
for name in ("RHEA9", "RHEA9 + Cui V-Zr"):
    db = Database.from_string(models.apply(models.MODELS[name]), fmt="tdb")
    st = lambda x, T: {p[0] for p in phases(db, ["V", "ZR"], [1 - x, x], T)[0]}

    def bis(f, lo, hi):
        while hi - lo > 1:
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) else (lo, m)
        return round((lo + hi) / 2)
    print(name, "| peritectic (C15 melts)", bis(lambda T: "C15_LAVES" in st(.34, T), 1450, 1750),
          "| eutectic (Zr side)", bis(lambda T: "LIQUID" not in st(.55, T), 1400, 1650),
          "| eutectoid", bis(lambda T: "BCC_A2" not in st(.8, T), 900, 1300))
    for T in (1073, 1173, 1273, 1373, 1473):
        a = {p[0]: p[1] for p in phases(db, ["V", "ZR"], [.8, .2], T)[0]}
        b = {p[0]: p[1] for p in phases(db, ["V", "ZR"], [.5, .5], T)[0]}
        print(f"   {T} K: Zr in bcc(V) {a.get('BCC_A2', [0, np.nan])[1]:.1f}, C15 {b['C15_LAVES'][1]:.1f}-{a['C15_LAVES'][1]:.1f} at.% Zr,"
              f" V in bcc(Zr) {b.get('BCC_A2', [np.nan])[0]:.1f} at.%")
