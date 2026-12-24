"""
Inputs for bcc cells with 6 to 25 % Al (see README.md).      python dft_low_al.py OUT_DIR PSEUDO_DIR [X ...]
"""
import os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "dft"))
from make_inputs import MASS, PP
from collect import find
SAME = {"c16_1": [(0, 0, 0)], "c16_100": [(0, 0, 0), (1, 0, 0)], "c16_110": [(0, 0, 0), (1, 1, 0)], "c16_111": [(0, 0, 0), (1, 1, 1)], "c16_o": [(0, 0, 0), (.5, .5, .5)],
        "c8_1": [(0, 0, 0)], "c8_s": [(0, 0, 0), (0, 1, 0)], "c8_o": [(0, 0, 0), (.5, .5, .5)]}      # positions of Al, units of a
S16 = [(i + s, j + s, k + s) for i in (0, 1) for j in (0, 1) for k in (0, 1) for s in (0, .5)]
S8 = [p for p in S16 if p[0] < 1]                                                                  # modulo (1,1,1): one of each pair p, p + (1,1,1)


def volume(x, al):
    r = pd.read_csv(os.path.join(HERE, "..", "dft", "results.csv")).set_index("X").loc[x]
    v0 = find(os.path.join(HERE, "..", "dft", "outputs"), x + "_bcc")[1]
    return float(np.polyval(np.polyfit([0, .25, .5], [v0, r.V_X3Al, r.V_B2], 2), al))


def write(out, pp, x, name):
    big = name.startswith("c16")
    sites, al = (S16 if big else S8), SAME[name]
    assert all(p in sites for p in al)
    n = len(sites)
    a = (2 * volume(x, len(al) / n)) ** (1 / 3) / 0.529177
    pos = "\n".join(f"  {'Al' if p in al else x} " + " ".join(f"{c / 2:.6f}" for c in p) for p in sites)
    k = 7 if big else 9
    with open(os.path.join(out, f"{x}_{name}.in"), "w") as f:
        f.write(f"""&control
  calculation='scf'
  prefix='{x}_{name}'
  pseudo_dir='{pp}'
  outdir='./tmp_{x}_{name}'
  tprnfor=.true.
  tstress=.false.
/
&system
  ibrav={1 if big else 3}
  celldm(1)={2 * a:.5f}
  nat={n}
  ntyp=2
  ecutwfc={os.environ.get('ECUT', '60')}
  ecutrho={os.environ.get('ERHO', '650')}
  occupations='smearing'
  smearing='mv'
  degauss=0.02
/
&electrons
  conv_thr=1e-7
  mixing_beta=0.4
/
ATOMIC_SPECIES
  Al {MASS['Al']} {PP['Al']}
  {x} {MASS[x]} {PP[x]}
ATOMIC_POSITIONS alat
{pos}
K_POINTS automatic
  {k} {k} {k} 0 0 0
""")


if __name__ == "__main__":
    out, pp = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    for x in sys.argv[3:] or ["Nb", "Ti", "Mo", "Ta", "Zr"]:
        for n in SAME:
            write(out, pp, x, n)
