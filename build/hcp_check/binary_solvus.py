"""
alpha-Ti (hcp) solvus of Mo and Ta in the binaries: RHEA9 against the SGTE assessments.

    python binary_solvus.py RHEA9.tdb SGTE_DATASET_DIR OUT_CSV

For each database and T = 773..1123 K, an overall composition inside alpha+beta is equilibrated and the
solute mole fraction of HCP_A3 is read off. Phases: RHEA9 BCC_A2, HCP_A3, LIQUID, OMEGA_C32
(no Ti-Mo or Ti-Ta compound exists); the binary datasets with all their phases.
"""
import sys
import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

rhea9, sgte, out = sys.argv[1:4]
TS = np.arange(773, 1124, 25.0)
DBS = [("RHEA9", rhea9, "MO"), ("RHEA9", rhea9, "TA")]
for tag in ["93Jin", "96Shi", "98Sau-LB", "99Chu", "16Yan", "18Hu", "20Jia", "23Dac"]:
    DBS.append((f"MoTi-{tag}", f"{sgte}/MoTi-{tag}.tdb", "MO"))
DBS.append(("MoTi-26fit (refit)", "../timo_refit/MoTi-26fit.tdb", "MO"))
DBS.append(("TaTi-98Sau-LB", f"{sgte}/TaTi-98Sau-LB.tdb", "TA"))

rows = []
for name, path, X in DBS:
    db = Database(path)
    comps = ["TI", X, "VA"]
    phases = ["BCC_A2", "HCP_A3", "LIQUID", "OMEGA_C32"] if name.startswith("RHEA9") else list(db.phases)
    for T in TS:
        xs = []
        for x0 in (0.02, 0.05, 0.10):
            eq = equilibrium(db, comps, phases, {v.X(X): x0, v.T: T, v.P: 101325, v.N: 1},
                             calc_opts={"pdens": 2000})
            ph = eq.Phase.values.squeeze()
            xx = eq.X.sel(component=X).values.squeeze()
            sel = [i for i, p in enumerate(ph) if p == "HCP_A3"]
            others = sorted(set(p for p in ph if p not in ("", "HCP_A3")))
            if sel and others:
                xs.append((float(xx[sel[0]]), "+".join(others)))
                break
        x_hcp, other = xs[0] if xs else (np.nan, "")
        rows.append(dict(database=name, solute=X, T=T, x_hcp=x_hcp, other_phase=other))
    print(name, X, " ".join(f"{r['T']:.0f}:{100*r['x_hcp']:.2f}" for r in rows if r["database"] == name and r["solute"] == X), flush=True)
pd.DataFrame(rows).to_csv(out, index=False, float_format="%.5f")
