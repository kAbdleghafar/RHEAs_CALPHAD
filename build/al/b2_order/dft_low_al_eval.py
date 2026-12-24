"""
Order energy factor K(x) of B2 at 12.5 and 25 % Al from the cells of dft_low_al.py, next to the database.
    python dft_low_al_eval.py DIR DB.tdb [OUT.csv]
E(x + d, x - d) = E(x) + K d^2 per atom, K = (S - O)/2 (README.md); kJ/mol. K < 0: order lowers the energy. At 50 % Al: K = 4 (E_B2 - E_random), random cell of ../dft/sqs.csv.
Database: K from G without the ideal mixing entropy at 0 K-like (298 K) and 1273 K. T_BW = ordering temperature of a pair model with this K alone, -2 K x (1 - x) / R (constant K).
"""
import os, sys, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "dft"))
from collect import find
from pycalphad import Database, calculate


def model(db, x, al, T, d=0.02):
    p = np.array([[al, 1 - al, al, 1 - al, 1.], [al + d, 1 - al - d, al - d, 1 - al + d, 1.]])
    order = np.argsort(["AL", x.upper()])
    p = np.column_stack([p[:, :2][:, order], p[:, 2:4][:, order], p[:, 4]])
    g = calculate(db, ["AL", x.upper(), "VA"], "B2_BCC", T=T, P=101325, N=1, points=p, output="GM").GM.values.ravel()
    s = 8.314462618 * T * .5 * (p[:, :4] * np.log(p[:, :4])).sum(1)
    e = g - s
    return (e[1] - e[0]) / d ** 2 / 1000


def main(d, tdb, out=None):
    db = Database(tdb)
    ref = pd.read_csv(os.path.join(HERE, "..", "dft", "results.csv")).set_index("X")
    sqs = pd.read_csv(os.path.join(HERE, "..", "dft", "sqs.csv")).set_index("cell")
    rows = []
    for x in ("Nb", "Ti", "Mo", "Ta", "Zr"):
        e0 = (find(d, x + "_bcc") or find(os.path.join(HERE, "..", "dft", "outputs"), x + "_bcc"))[0]      # same cutoff as the cells, if it is there
        E = lambda n: (lambda r: None if r is None else r[0])(find(d, f"{x}_{n}"))
        for al, c, m in ((.125, "c16", 16), (.25, "c8", 8)):
            one, o = E(c + "_1"), E(c + "_o")
            s = [E("c16_100"), E("c16_110"), E("c16_111")] if m == 16 else [E("c8_s")]
            if None in s + [one, o]:
                continue
            same = np.average(s, weights=[3, 3, 1]) if m == 16 else s[0]
            r = 2 * one - e0                                    # per atom; the volume of the reference cells differs (own volume at each composition)
            S, O = (m / 2 - 1) * m * (same - r), m / 2 * m * (o - r)
            rows.append(dict(X=x, Al=al, K_DFT=(S - O) / 2, same_minus_diff_per_pair=m * (same - o)))
        rows.append(dict(X=x, Al=.5, K_DFT=4 * (ref.E_B2[x] - sqs.E_random_SQS[x + "Al_sqs8"])))
        for r in rows:
            if r["X"] == x:
                r["K_model_298"], r["K_model_1273"] = model(db, x, r["Al"], 298.15), model(db, x, r["Al"], 1273.)
                r["T_BW_DFT"] = max(0, -2 * r["K_DFT"] * 1000 * r["Al"] * (1 - r["Al"]) / 8.314462618)
    t = pd.DataFrame(rows).round({"Al": 3}).round({c: 1 for c in rows[0] if c not in ("X", "Al")} | {k: 1 for k in ("K_DFT", "same_minus_diff_per_pair", "K_model_298", "K_model_1273", "T_BW_DFT")})
    print(t.to_string(index=False))
    if out:
        t.to_csv(out, index=False)


if __name__ == "__main__":
    main(*sys.argv[1:])
