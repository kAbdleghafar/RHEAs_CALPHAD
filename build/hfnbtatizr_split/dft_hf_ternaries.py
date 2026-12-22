"""python dft_hf_ternaries.py ML_RHEAs/data/C44_extended_2NN_network_descriptors.csv -> dft_hf_ternaries.txt
Do the ML_RHEAs SQS energies (PBEsol, bcc) want a ternary excess in Hf-Nb-Ta-Ti-Zr? Joint fit of 5 element energies, 10 binary L0 (optional L1)
and one ternary L0 shared by all Hf ternaries (T_Hf) or by the other four (T_0). DFT binaries only, nothing from RHEA9."""
import itertools
import os
import sys
import numpy as np
import pandas as pd
E = ["Hf", "Nb", "Ta", "Ti", "Zr"]
d = pd.read_csv(sys.argv[1])
el = [c for c in d.columns if c.endswith("_at%")]
x = d[el].fillna(0.0)
d = d[x[[f"{e}_at%" for e in E]].sum(axis=1) > 99.9]
X = d[[f"{e}_at%" for e in E]].fillna(0).to_numpy() / 100
y = d["E_total_eV_per_atom"].to_numpy() * 96.485332
n = (X > 0).sum(1)
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dft_hf_ternaries.txt"), "w")


def p(*a):
    print(*a); print(*a, file=out)


p("cells by number of elements:", dict(zip(*[v.tolist() for v in np.unique(n, return_counts=True)])))
P = list(itertools.combinations(range(5), 2))
T = list(itertools.combinations(range(5), 3))
p("binary cells:", {E[i] + "-" + E[j]: int(((X[:, [i, j]] > 0).all(1) & (n == 2)).sum()) for i, j in P})
p("ternary cells:", {"-".join(E[i] for i in t): int(((X[:, t] > 0).all(1) & (n == 3)).sum()) for t in T})
for L1 in (0, 1):
    A = [X] + [np.c_[[X[:, i] * X[:, j] for i, j in P]].T] + ([np.c_[[X[:, i] * X[:, j] * (X[:, i] - X[:, j]) for i, j in P]].T] if L1 else [])
    base = np.hstack(A)
    hf = sum(X[:, t].prod(1) for t in T if 0 in t)
    no = sum(X[:, t].prod(1) for t in T if 0 not in t)
    for nm, M in (("no ternary", base), ("T_Hf, T_0", np.c_[base, hf, no])):
        c, _, r, _ = np.linalg.lstsq(M, y, rcond=None)
        dof = len(y) - r
        res = y - M @ c
        s = np.sqrt(res @ res / max(dof, 1))
        cov = np.linalg.pinv(M.T @ M) * s ** 2
        p(f"L1 {'yes' if L1 else 'no'}, {nm}: rank {r}/{M.shape[1]}, dof {dof}, residual sd {s:.2f} kJ/mol" + (f"; T_Hf {c[-2]:+.0f} +- {cov[-2, -2] ** .5:.0f}, T_0 {c[-1]:+.0f} +- {cov[-1, -1] ** .5:.0f} kJ/mol" if M is not base else ""))
