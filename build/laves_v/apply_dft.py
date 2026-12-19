"""
Put the C15 DFT results into RHEA9 (a test copy) and check them against phase equilibria.

    python apply_dft.py dft/results.csv dft/mixing.csv OUT_DIR [--raw]

DFT proposes (dft/README.md):
  - endmembers that RHEA9 only estimates (+60000 J/mol-formula): V:NB, V:TI, W:TA, W:NB, CR:W, V:W.
    Each is set to 3*(E_f(DFT) + delta_family) kJ/mol-formula above the SER, where delta_family is the
    mean offset dH_RHEA9 - E_f(DFT) of the assessed compounds with the same small-site element
    (V: V2Zr, V2Hf, V2Ta; W: W2Hf, W2Zr; Cr: Cr2Ta, Cr2Nb, Cr2Zr, Cr2Hf, Cr2Ti). It corrects the
    0 K DFT energies for what the assessments put in (vibrational stabilisation of ZrV2/HfV2 etc.).
    --raw: no offset.
  - regular sublattice interactions from the mixed cells: L(C15,V:NB,ZR), L(C15,V:TI,ZR), L(C15,V:HF,NB),
    L(C15,V:HF,TI) on the large site; L(C15,CR,W:TA), L(C15,V,W:TA) on the small site.
Phase equilibria decide:
  1. binaries without a Laves phase (V-Nb, V-Ti, Ta-W, Nb-W, Cr-W, V-W) must stay Laves-free (800-2000 K);
  2. the annealed V/W-Laves alloys: NbTiV2Zr 1473 K, HfNbTiVZr 1073 K, CrTaVW family 1773 K.
Writes OUT_DIR/RHEA9_lavesDFT[_raw].tdb, OUT_DIR/parameters.csv, OUT_DIR/checks.csv.
"""
import os
import re
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
FAMILY = {"V": ["V2Zr", "V2Hf", "V2Ta"], "W": ["W2Hf", "W2Zr"],
          "Cr": ["Cr2Ta", "Cr2Nb", "Cr2Zr", "Cr2Hf", "Cr2Ti"]}
NEW_END = {"V2Nb": ("V", "NB"), "V2Ti": ("V", "TI"), "W2Ta": ("W", "TA"), "W2Nb": ("W", "NB"),
           "Cr2W": ("CR", "W"), "V2W": ("V", "W")}
MIX = {"V4ZrNb": "L(C15_LAVES,V:NB,ZR;0)", "V4ZrTi": "L(C15_LAVES,V:TI,ZR;0)",
       "V4HfNb": "L(C15_LAVES,V:HF,NB;0)", "V4HfTi": "L(C15_LAVES,V:HF,TI;0)",
       "Cr2W2Ta2": "L(C15_LAVES,CR,W:TA;0)", "V2W2Ta2": "L(C15_LAVES,V,W:TA;0)"}
SER = {"V": "GHSERVV", "W": "GHSERWW", "CR": "GHSERCR", "NB": "GHSERNB", "TI": "GHSERTI", "TA": "GHSERTA"}
PH = ["BCC_A2", "C15_LAVES", "HCP_A3", "LIQUID"]


def build(res, mix, raw):
    r = res.set_index("cell")
    delta = {}
    for fam, cells in FAMILY.items():
        ok = [c for c in cells if c in r.index]
        delta[fam] = 0.0 if raw else float(np.mean([r.at[c, "dH_RHEA9_kJ_per_atom"] - r.at[c, "E_f_kJ_per_atom"]
                                                     for c in ok]))
    txt = open(TDB).read()
    rows = []
    for cell, (A, B) in NEW_END.items():
        if cell not in r.index:
            continue
        fam = cell.split("2")[0]
        H = 3e3 * (r.at[cell, "E_f_kJ_per_atom"] + delta[fam])  # J/mol-formula
        new = f"PARAMETER G(C15_LAVES,{A}:{B};0) 298.15 {H:+.1f}+{SER[B]}+2*{SER[A]}; 6000 N !\n"
        txt, n = re.subn(rf"PARAMETER G\(C15_LAVES,{A}:{B};0\).*?!\n", new, txt, flags=re.S)
        assert n == 1, cell
        rows.append(dict(parameter=f"G(C15_LAVES,{A}:{B};0)", value_J=round(H), source=f"DFT {cell} + delta_{fam} {delta[fam]:+.2f} kJ/mol-atom",
                         RHEA9_before="+60000 (estimate)"))
    m = mix.set_index("cell")
    for cell, par in MIX.items():
        if cell not in m.index:
            continue
        L = float(m.at[cell, "L_regular_J_per_formula"])
        txt += f"PARAMETER {par} 298.15 {L:+.1f}; 6000 N !\n"
        rows.append(dict(parameter=par, value_J=round(L), source=f"DFT {cell} (ordered cell)", RHEA9_before="0"))
    return txt, pd.DataFrame(rows), delta


def phases(db, x, T):
    els = sorted(x)
    conds = {v.T: T, v.P: 101325, v.N: 1, **{v.X(e): x[e] for e in els[:-1]}}
    e = equilibrium(db, els + ["VA"], PH, conds, calc_opts={"pdens": 1000})
    out = {}
    for p, f in zip(e.Phase.values.squeeze(), e.NP.values.squeeze()):
        if p and f > 1e-4:
            out[p] = out.get(p, 0) + float(f)
    return out


def checks(db):
    rows = []
    for a, b in (("V", "NB"), ("V", "TI"), ("W", "TA"), ("W", "NB"), ("CR", "W"), ("V", "W")):
        hits = []
        for T in (800, 1000, 1200, 1400, 1600, 1800, 2000):
            for xa in np.arange(0.1, 0.95, 0.05):
                o = phases(db, {a: round(xa, 3), b: round(1 - xa, 3)}, T)
                if "C15_LAVES" in o:
                    hits.append(f"{T}K x{a}={xa:.2f}")
                    break
        rows.append(dict(check=f"binary {a}-{b}: no C15", result="none" if not hits else "C15 at " + "; ".join(hits),
                         passed=not hits))
    for name, x, T, obs in (("NbTiV2Zr", dict(NB=.2, TI=.2, V=.4, ZR=.2), 1473, "2BCC+Sec."),
                            ("NbTiVZr", dict(NB=.25, TI=.25, V=.25, ZR=.25), 1473, "BCC (+cooling precipitates)"),
                            ("HfNbTiVZr", dict(HF=.2, NB=.2, TI=.2, V=.2, ZR=.2), 1073, "BCC+Laves"),
                            ("CrTaVW", dict(CR=.25, TA=.25, V=.25, W=.25), 1773, "BCC+Laves"),
                            ("Cr24Ta24Ti4V24W24", dict(CR=.24, TA=.24, TI=.04, V=.24, W=.24), 1773, "BCC+Laves"),
                            ("Cr23Ta23Ti7V23W23", dict(CR=.23, TA=.23, TI=.07, V=.23, W=.24), 1773, "BCC+Laves")):
        o = phases(db, x, T)
        rows.append(dict(check=f"{name} {T} K (observed {obs})",
                         result="+".join(f"{p} {f:.2f}" for p, f in sorted(o.items())),
                         passed=("C15_LAVES" in o) == ("Laves" in obs or "Sec." in obs)))
    return pd.DataFrame(rows)


def main(res_csv, mix_csv, out, raw=False):
    os.makedirs(out, exist_ok=True)
    txt, pars, delta = build(pd.read_csv(res_csv), pd.read_csv(mix_csv), raw)
    tag = "_raw" if raw else ""
    with open(os.path.join(out, f"RHEA9_lavesDFT{tag}.tdb"), "w") as f:
        f.write(txt)
    pars.to_csv(os.path.join(out, f"parameters{tag}.csv"), index=False)
    print("family offsets (kJ/mol-atom):", {k: round(x, 2) for k, x in delta.items()})
    print(pars.to_string(index=False))
    c = checks(Database(txt))
    c.to_csv(os.path.join(out, f"checks{tag}.csv"), index=False)
    print(c.to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], raw="--raw" in sys.argv)
