"""
The annealed benchmark with the open first-principles databases of RAPTOR instead of RHEA9.

    git clone https://github.com/Materials-Modelling-Microscopy/RAPTor      # MIT licence; commit 17b5795 was used
    python run_raptor.py <clone>/external/Rapid_Phase_Field_Prediction/input/tdb annealed_raptor.csv [--workers 4]

RAPTOR (Omprakash et al., arXiv:2609.06627 and arXiv:2611.26866) has one TDB file per element system: bcc, hcp and
fcc solutions from DFT mixing enthalpies, and ordered compounds from 0 K DFT energies. The files are not copied here.

Every entry of ../annealed/annealed_benchmark.csv is calculated at its heat-treatment temperature with the solver of
../../calphad_screen.py (seeded repeated equilibria; temperatures within 200 K of it serve as extra starting points).
"""
import argparse
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", ".."), os.path.join(HERE, "..", "annealed")]
import calphad_screen as cs  # noqa: E402
from run_annealed import parse  # noqa: E402


def job(j):
    folder, alloy, temps = j
    x = parse(alloy)
    cs._W.clear()
    cs._init(os.path.join(folder, "-".join(sorted(x)) + ".tdb"))
    cs._use_system(x)
    grid = sorted({float(t + d) for t in temps for d in range(-200, 201, 50)})
    best = cs._robust(x, grid, {})
    out = {}
    for T, (_, phases) in zip(grid, best):
        if T in temps:
            main = max(p[1] for p in phases)
            out[T] = (cs._label(phases), round(main, 3))
    return alloy, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    b = pd.read_csv(os.path.join(HERE, "..", "annealed", "annealed_benchmark.csv"), comment="#")
    jobs = [(a.folder, al, [float(t) for t in sorted(g.T_K.unique())]) for al, g in b.groupby("alloy", sort=False)]
    with Pool(a.workers, maxtasksperchild=4) as pool:
        res = dict(pool.imap_unordered(job, jobs))
    b["predicted"] = [res[r.alloy][float(r.T_K)][0] for r in b.itertuples()]
    b["largest_fraction"] = [res[r.alloy][float(r.T_K)][1] for r in b.itertuples()]
    b[["alloy", "T_K", "observed", "predicted", "largest_fraction", "exclude"]].to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
