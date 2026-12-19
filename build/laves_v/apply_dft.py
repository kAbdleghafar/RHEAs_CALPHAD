"""
Put the C15 DFT results into test copies of RHEA9 and let phase equilibria decide.

    python apply_dft.py dft/results.csv dft/mixing.csv OUT_DIR

DFT proposes (see dft/README.md for why raw 0 K formation energies are not used directly):
  V:NB, V:TI (RHEA9 estimate +60000 J/mol-formula). bcc-relative mapping: the C15 enthalpy is put at
      H_bcc,RHEA9(V2X) + [E(C15) - E(bcc SQS)]_DFT + c_V, where c_V is the mean of
      [H(C15) - H_bcc]_RHEA9 - [E(C15) - E(bcc SQS)]_DFT over the assessed V2Zr, V2Hf, V2Ta
      (it absorbs what 0 K DFT misses for these Laves phases, e.g. vibrational stabilisation).
  large-site interactions from the mixed cells: L(C15,V:NB,ZR), L(C15,V:TI,ZR), L(C15,V:HF,NB), L(C15,V:HF,TI)
      (differences between C15 cells; a constant offset of the V-Laves cancels).
  W endmembers W:TA, W:NB, CR:W, V:W: raw DFT formation energy (no bcc SQS for them), and
  small-site L(C15,CR,W:TA), L(C15,V,W:TA) from the mixed cells (provisional: W2Ta may be unstable in C15).
Variants: see VARIANTS. Checks (phase equilibria decide):
  1. binaries without a Laves phase (V-Nb, V-Ti, Ta-W, Nb-W, Cr-W, V-W) stay Laves-free at 800-2000 K;
  2. the annealed V/W-Laves alloys and NbTiVZr (single bcc at 1473 K is the likely equilibrium).
Writes OUT_DIR/parameters.csv, OUT_DIR/checks.csv and OUT_DIR/RHEA9_<variant>.tdb.
"""
import os
import re
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")
SER = {"V": "GHSERVV", "W": "GHSERWW", "CR": "GHSERCR", "NB": "GHSERNB", "TI": "GHSERTI", "TA": "GHSERTA"}
PH = ["BCC_A2", "C15_LAVES", "HCP_A3", "LIQUID"]
VARIANTS = {
    "V_end": ["V:NB", "V:TI"],
    "V_end+L": ["V:NB", "V:TI", "V:NB,ZR", "V:TI,ZR", "V:HF,NB", "V:HF,TI"],
    "V_L_only": ["V:NB,ZR", "V:TI,ZR", "V:HF,NB", "V:HF,TI"],
    "W_end": ["W:TA", "W:NB", "CR:W", "V:W"],
    "W_end+L": ["W:TA", "W:NB", "CR:W", "V:W", "CR,W:TA", "V,W:TA"],
}


def proposals(res, mix):
    for col in ("E_C15_minus_bccSQS_DFT", "H_C15_minus_bcc_RHEA9"):
        if col not in res:
            res[col] = np.nan
    r = res.set_index("cell")
    m = mix.set_index("cell")
    P = {}
    cal = [r.at[c, "H_C15_minus_bcc_RHEA9"] - r.at[c, "E_C15_minus_bccSQS_DFT"]
           for c in ("V2Zr", "V2Hf", "V2Ta") if c in r.index and np.isfinite(r.at[c, "E_C15_minus_bccSQS_DFT"])]
    cV = float(np.mean(cal)) if cal else np.nan
    for cell, X in (("V2Nb", "NB"), ("V2Ti", "TI")):
        if cell in r.index and np.isfinite(r.at[cell, "E_C15_minus_bccSQS_DFT"]) and np.isfinite(cV):
            Hb = r.at[cell, "dH_RHEA9_kJ_per_atom"] - r.at[cell, "H_C15_minus_bcc_RHEA9"]  # RHEA9 bcc H(V2X)
            H = Hb + r.at[cell, "E_C15_minus_bccSQS_DFT"] + cV
            P[f"V:{X}"] = ("G", 3e3 * H, f"bcc-relative: H_bcc {Hb:+.2f} + DFT {r.at[cell, 'E_C15_minus_bccSQS_DFT']:+.2f} + c_V {cV:+.2f} kJ/mol-atom")
    for cell, key in (("W2Ta", "W:TA"), ("W2Nb", "W:NB"), ("Cr2W", "CR:W"), ("V2W", "V:W")):
        if cell in r.index:
            P[key] = ("G", 3e3 * r.at[cell, "E_f_kJ_per_atom"], f"raw DFT E_f {r.at[cell, 'E_f_kJ_per_atom']:+.2f} kJ/mol-atom")
    for cell, key in (("V4ZrNb", "V:NB,ZR"), ("V4ZrTi", "V:TI,ZR"), ("V4HfNb", "V:HF,NB"), ("V4HfTi", "V:HF,TI"),
                      ("Cr2W2Ta2", "CR,W:TA"), ("V2W2Ta2", "V,W:TA")):
        if cell in m.index:
            P[key] = ("L", float(m.at[cell, "L_regular_J_per_formula"]), f"DFT {cell} (ordered cell)")
    return P, cV, cal


def build(P, keys):
    txt = open(TDB).read()
    for k in keys:
        kind, val, _ = P[k]
        if kind == "G":
            A, B = k.split(":")
            new = f"PARAMETER G(C15_LAVES,{A}:{B};0) 298.15 {val:+.1f}+{SER[B]}+2*{SER[A]}; 6000 N !\n"
            txt, n = re.subn(rf"PARAMETER G\(C15_LAVES,{A}:{B};0\).*?!\n", new, txt, flags=re.S)
            assert n == 1, k
        else:
            txt += f"PARAMETER L(C15_LAVES,{k};0) 298.15 {val:+.1f}; 6000 N !\n"
    return txt


def phases(db, x, T):
    els = sorted(x)
    conds = {v.T: T, v.P: 101325, v.N: 1, **{v.X(e): x[e] for e in els[:-1]}}
    e = equilibrium(db, els + ["VA"], PH, conds, calc_opts={"pdens": 1000})
    out = {}
    for p, f in zip(e.Phase.values.squeeze(), e.NP.values.squeeze()):
        if p and f > 1e-4:
            out[p] = out.get(p, 0) + float(f)
    return out


BINARIES = {"V": [("V", "NB"), ("V", "TI")], "W": [("W", "TA"), ("W", "NB"), ("CR", "W"), ("V", "W")]}
ALLOYS = {"V": [("NbTiV2Zr", dict(NB=.2, TI=.2, V=.4, ZR=.2), 1473, True),
                ("NbTiVZr", dict(NB=.25, TI=.25, V=.25, ZR=.25), 1473, False),
                ("HfNbTiVZr", dict(HF=.2, NB=.2, TI=.2, V=.2, ZR=.2), 1073, True),
                ("CrNbTiVZr", dict(CR=.2, NB=.2, TI=.2, V=.2, ZR=.2), 1473, True)],
          "W": [("CrTaVW", dict(CR=.25, TA=.25, V=.25, W=.25), 1773, True),
                ("Cr24Ta24Ti4V24W24", dict(CR=.24, TA=.24, TI=.04, V=.24, W=.24), 1773, True),
                ("NbTaTiW", dict(NB=.25, TA=.25, TI=.25, W=.25), 1673, False),
                ("MoNbTaTiW", dict(MO=.2, NB=.2, TA=.2, TI=.2, W=.2), 1673, False),
                ("CrNbTiW", dict(CR=.25, NB=.25, TI=.25, W=.25), 1673, True)]}


def checks(db, fam, variant):
    rows = []
    for a, b in BINARIES[fam]:
        hits = []
        for T in (800, 1000, 1200, 1400, 1600, 1800, 2000):
            for xa in np.arange(0.1, 0.95, 0.05):
                if "C15_LAVES" in phases(db, {a: round(xa, 3), b: round(1 - xa, 3)}, T):
                    hits.append(f"{T}K x{a}={xa:.2f}")
                    break
        rows.append(dict(variant=variant, check=f"binary {a}-{b}: no C15", result="none" if not hits else "C15 at " + "; ".join(hits),
                         passed=not hits))
    for name, x, T, laves_obs in ALLOYS[fam]:
        o = phases(db, x, T)
        rows.append(dict(variant=variant, check=f"{name} {T} K: Laves {'observed' if laves_obs else 'not observed'}",
                         result="+".join(f"{p} {f:.2f}" for p, f in sorted(o.items())),
                         passed=("C15_LAVES" in o) == laves_obs))
    return rows


def main(res_csv, mix_csv, out):
    os.makedirs(out, exist_ok=True)
    P, cV, cal = proposals(pd.read_csv(res_csv), pd.read_csv(mix_csv))
    print(f"c_V = {cV:+.2f} kJ/mol-atom from {np.round(cal, 2)}")
    pd.DataFrame([dict(parameter=k, kind=a, value_J=round(b), source=c) for k, (a, b, c) in P.items()]).to_csv(
        os.path.join(out, "parameters.csv"), index=False)
    rows = []
    base = Database(TDB)
    for fam in ("V", "W"):
        rows += checks(base, fam, "RHEA9")
    for name, keys in VARIANTS.items():
        if not all(k in P for k in keys):
            print("skip", name)
            continue
        txt = build(P, keys)
        with open(os.path.join(out, f"RHEA9_{name}.tdb"), "w") as f:
            f.write(txt)
        rows += checks(Database(txt), name[0], name)
        print(pd.DataFrame(rows[-6:]).to_string(index=False), flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(out, "checks.csv"), index=False)


if __name__ == "__main__":
    main(*sys.argv[1:4])
