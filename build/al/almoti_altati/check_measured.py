"""
Annealed Al-Mo-Ti and Al-Ta-Ti alloys of the two papers (measured_alloys.csv: Table 2 of 18Wit and of 11Wit, measured compositions, at.%) against one or more databases.
The authors fitted to these alloys; here they show what is lost by the change of the binaries.

    python check_measured.py MO|TA DB.tdb [DB2.tdb ...]

Letters: b bcc (ordered or not), a hcp or D0_19 (not distinguished: slow cooling orders hcp), g L1_0, d A15, s sigma, e D0_22, z Al5Ti2, k Al69Ta39, f Al38Ta48, o O phase, t B8_2, m Al6MoTi3, y Al2Ti.
Solved with ../test/robust.py. A measured set counts as found if the calculation gives the same letters; amounts below 1 % are ignored. In brackets: driving force (J/mol) at which a missing phase would appear.
"""
import csv
import os
import sys
import warnings

import numpy as np
from pycalphad import Database, calculate, variables as v

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "test"))
from robust import robust_eq  # noqa: E402

warnings.filterwarnings("ignore")
L = {"BCC_A2": "b", "B2_BCC": "b", "BCC_B2": "b", "HCP_A3": "a", "ALTI3_D019": "a", "ALM3_D019": "a", "ALTI_L10": "g", "ALTI": "g", "GAMMA": "g", "ALM3_A15": "d", "DELTA_A15": "d", "SIGMA": "s", "SIGMA_D8B": "s",
     "AL3M_D022": "e", "EPSILON": "e", "AL3TI_LT": "e", "AL3M_L": "e", "EPSILON_L": "e", "AL5TI2": "z", "ZETA_AL5TI2": "z", "AL69TA39": "k", "KAPPA": "k", "AL38TA48": "f", "PHI_ALTA": "f", "ALTATI2_O": "o", "O_ALTATI2": "o",
     "TI3TAAL2_B82": "t", "TAU_B82": "t", "AL6MOTI3": "m", "GAMMA_PRIME": "m", "AL2TI": "y", "ETA_AL2TI": "y", "LIQUID": "L"}
M, C = sys.argv[1], ["AL", sys.argv[1], "TI", "VA"]
rows = [r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "measured_alloys.csv"))) if r["system"] == M]
res = {}
for name in sys.argv[2:]:
    db = Database(name)
    ph = [p for p in db.phases if p not in ("A2_BCC", "GAS", "BCC_A2") and all({q.name for q in c} & set(C) for c in db.phases[p].constituents)]
    for i, r in enumerate(rows):
        T, al, m = float(r["T_K"]), float(r["Al"]), float(r["M"])
        out, info = robust_eq(db, {"Al": al, M.capitalize(): m, "Ti": 100 - al - m}, T, bcc="BCC_B2" if "BCC_B2" in db.phases else "B2_BCC")
        got = {}
        for p, n, *_ in out:
            if n > .01:
                got[L.get(p, p)] = got.get(L.get(p, p), 0) + n
        mu, miss = np.array([info["mu"][q] for q in C[:-1]]), []
        for k in set(r["phases"].split("+")) - set(got):
            d = 1e9
            for p in ph:
                if L.get(p) == k:
                    c = calculate(db, C, p, T=T, P=101325, N=1, pdens=2000)
                    d = min(d, float(np.min(c.GM.values.squeeze() - c.X.values.squeeze() @ mu)))                # C is in alphabetical order, as the components
            miss.append(f"{k} {d:.0f}")
        res[name, i] = (set(got) == set(r["phases"].split("+")), "+".join(f"{k}{100 * n:.0f}" for k, n in sorted(got.items(), key=lambda q: -q[1])) + (f" [{', '.join(miss)}]" if miss else ""))
for i, r in enumerate(rows):
    print(f"{M} {r['no']:>2} Al{r['Al']} {M.capitalize()}{r['M']} {r['T_K']} K  measured {r['phases']:6s} | " + " | ".join(("ok  " if res[n, i][0] else "    ") + res[n, i][1] for n in sys.argv[2:]))
print(f"{M}: same phases in " + ", ".join(f"{sum(res[n, i][0] for i in range(len(rows)))} of {len(rows)} ({os.path.basename(n)})" for n in sys.argv[2:]))
