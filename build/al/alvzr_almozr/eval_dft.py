"""
L0(Al,V:Zr) of C14 from the cells of ../dft/make_laves_c14_zr.py, as in ../dft/laves_al_eval.py.    python eval_dft.py DIR
L = 3 [E(y) - (1 - y) E(V2Zr) - y E(Al2Zr)] / (y (1 - y)), J per mole of formula; all four cells in C14; energies after -P^2 V / (2 B), B = 140 GPa. The elements cancel.
Rule (README.md, before the calculation): mean of the two cells, at most -48 and at least -80 kJ; C15 13 kJ above.
"""
import glob, lzma, os, re, sys
RY = 1312.7497
E = {}
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*Zr4_C14.out*"))):
    t = lzma.open(f, "rt").read() if f.endswith("xz") else open(f).read(); n = os.path.basename(f).split(".")[0]
    if "JOB DONE" not in t or "bfgs converged" not in t:
        continue
    e = float(re.findall(r"^! +total energy +=\s+(-?\d+\.\d+)", t, re.M)[-1]) / 12 * RY; p = float(re.findall(r"P=\s*(-?\d+\.\d+)", t)[-1]) / 10; v = float(re.findall(r"unit-cell volume +=\s+(\d+\.\d+)", t)[0]) * .148185 / 12
    E[n] = e - p * p * v / 2 / 140 * .6022; print(f"{n:14s} P {p:6.2f} GPa  correction {-p * p * v / 2 / 140 * .6022:7.3f} kJ/mol of atoms")
L = [3000 * (E[f"{c}_C14"] - (1 - y) * E["V8Zr4_C14"] - y * E["Al8Zr4_C14"]) / y / (1 - y) for c, y in (("Al2V6Zr4", .25), ("Al6V2Zr4", .75))]
m = sum(L) / 2; c = min(max(m, -80000), -48000)
print(f"L, Al on 2a {L[0]:.0f}, Al on 6h {L[1]:.0f}, mean {m:.0f} J per formula -> L0(C14) {c:.0f}, L0(C15) {c + 13000:.0f}")
