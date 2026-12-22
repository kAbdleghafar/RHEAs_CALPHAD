"""
How much of the DFT enthalpy can the Ti-W phase diagram take?   python scan_tiw.py SGTE_DATASET_DIR > scan_tiw.txt

bcc enthalpy = (1 - f) x 96Jon + f x corrected DFT (dft_tiw.py), or + f x the enthalpy of 93Jon, whose shape is smoother. For each f two bcc entropy terms and two liquid terms are fitted to Rudy's gap, solidus,
collapse points (lower limit of the liquidus) and dashed liquidus.
"""
from multiprocessing import Pool

import numpy as np

from dft_tiw import HL, fit

H96 = np.array([4313., 9768., 0, 0])
H93 = np.array([-10853., 30186, -9019, 0])
FS = [(f, "DFT") for f in (0, .2, .35, .5, .65, 1.)] + [(.5, "93Jon"), (1., "93Jon")]


def mix(q):
    return (1 - q[0]) * H96 + q[0] * (HL if q[1] == "DFT" else H93)


def job(q):
    return fit(mix(q), 2, drawn=True, short=True)


if __name__ == "__main__":
    print("towards f  dH(.5)  solidus  liquidus vs  gap top  gap, 1125 C  points   mixing entropy left   Gex 1473 K (kJ/mol)   cost   L0, L1: b (J/mol/K); liquid (kJ/mol)")
    print("            kJ/mol    rms K  dashed rms K        C      at.% W  of 10     .25  .5  .75 (J/mol/K)     .25  .5  .75")
    with Pool(4) as pool:
        for q0, d in zip(FS, pool.imap(job, FS, chunksize=1)):
            h = mix(q0)[0] / 4e3
            print(f"{q0[1]:5s} {q0[0]:4.2f} {h:7.1f} {d['solidus']:8.0f} {d['drawn']:12.0f} {d['top']:8d}   {str(d['gap']):>11s} {d['points']:6d}     " + " ".join(f"{q:4.1f}" for q in d["left"]) + "           " + " ".join(f"{q:4.1f}" for q in d["gex"])
                  + f"  {d['cost']:7.1f}   " + ", ".join(f"{q:.2f}" for q in d["bcc"][1]) + "; " + ", ".join(f"{q:.1f}" for q in d["liq"]))
