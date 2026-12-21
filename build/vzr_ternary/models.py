"""Published Nb-V-Zr (Sun et al. 2024) and Ti-V-Zr (Cui et al. 2016) parameters, and trial versions of RHEA9 made from them.

Parameters are J/mol of formula units. One misprint is corrected: Sun's Table 4 gives L0(liquid,V,Zr) = -160000 + 13.652T,
but its source (Cui, Table 5) has -15999.99 + 13.6515T.
In C14/C15 the sublattice order is (V-site)2(Zr-site)1; `D` maps "i:j" to the excess over 2 GHSER_i + GHSER_j."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RHEA9 = os.path.join(HERE, "RHEA9_before.tdb")
ELS = ["CR", "HF", "MO", "NB", "TA", "TI", "V", "W", "ZR"]


def g(ph, i, j, dg):
    f = lambda e: "GHSER" + (e if len(e) == 2 else e * 2)
    return (f"G({ph},{i}:{j};0)", f"{dg}+2*{f(i)}+{f(j)}" if i != j else f"{dg}+3*{f(i)}")


# V-Zr of Cui et al. 2016 (also used by Sun et al. 2024)
VZR_CUI = [("L(LIQUID,V,ZR;0)", "-15999.99+13.6515*T"), ("L(LIQUID,V,ZR;1)", "2835.36-1.9742*T"), ("L(LIQUID,V,ZR;2)", "-4176.74"),
           ("L(BCC_A2,V,ZR:VA;0)", "17872.99+8.7539*T"), ("L(BCC_A2,V,ZR:VA;1)", "-3208.60+4.8481*T"), ("L(BCC_A2,V,ZR:VA;2)", "0"),
           ("L(HCP_A3,V,ZR:VA;0)", "116615.15+2.8664*T"), ("L(HCP_A3,V,ZR:VA;1)", "89336.23+5.0607*T"),
           g("C15_LAVES", "V", "ZR", "-10796.71+3.8144*T"), g("C15_LAVES", "ZR", "V", "40796.71-3.8144*T"),
           ("L(C15_LAVES,V:V,ZR;0)", "4086.75+9.5308*T"), ("L(C15_LAVES,ZR:V,ZR;0)", "4086.75+9.5308*T"),
           ("L(C15_LAVES,V,ZR:ZR;0)", "35860.62+12.7268*T"), ("L(C15_LAVES,V,ZR:V;0)", "35860.62+12.7268*T")]

# Nb-V-Zr of Sun et al. 2024
SUN_SOL = [("L(LIQUID,NB,V,ZR;0)", "98570+39*T"), ("L(LIQUID,NB,V,ZR;1)", "-28530-50*T"), ("L(LIQUID,NB,V,ZR;2)", "-39970+5*T"),
           ("L(BCC_A2,NB,V,ZR:VA;0)", "-42537+39.185*T"), ("L(BCC_A2,NB,V,ZR:VA;1)", "-38745+32.635*T"),
           ("L(BCC_A2,NB,V,ZR:VA;2)", "-52421+32.586*T"), ("L(HCP_A3,NB,V,ZR:VA;0)", "-116615+2.866*T"),
           ("L(HCP_A3,NB,V,ZR:VA;1)", "35000+5*T"), ("L(HCP_A3,NB,V,ZR:VA;2)", "-9520-10*T")]
SUN_C15 = [g("C15_LAVES", "ZR", "NB", "17000"), g("C15_LAVES", "NB", "ZR", "17000"), g("C15_LAVES", "V", "NB", "15000"),
           g("C15_LAVES", "NB", "V", "15000"), ("L(C15_LAVES,V,ZR:NB;0)", "69861+5.144*T"),
           ("L(C15_LAVES,V:NB,ZR;0)", "15087-5.831*T"), ("L(C15_LAVES,NB,V:ZR;0)", "-6551-0.623*T")]
SUN_C14 = [g("C14_LAVES", "V", "V", "15000"), g("C14_LAVES", "ZR", "NB", "16000+1.4*T"), g("C14_LAVES", "V", "ZR", "-10121+5.814*T"),
           g("C14_LAVES", "ZR", "V", "40121-5.814*T"), g("C14_LAVES", "V", "NB", "18000"), g("C14_LAVES", "NB", "V", "18000"),
           g("C14_LAVES", "NB", "ZR", "14000+1.4*T"), ("L(C14_LAVES,V,ZR:ZR;0)", "35017+5.077*T"),
           ("L(C14_LAVES,V,ZR:V;0)", "35017+5.077*T"), ("L(C14_LAVES,V:V,ZR;0)", "15002+5.531*T"),
           ("L(C14_LAVES,ZR:V,ZR;0)", "15002+5.531*T"), ("L(C14_LAVES,NB,ZR:ZR;0)", "-8330+13*T"),
           ("L(C14_LAVES,NB,ZR:NB;0)", "-8330+13*T"), ("L(C14_LAVES,V,ZR:NB;0)", "29633-5*T"),
           ("L(C14_LAVES,NB,V:ZR;0)", "-9987-0.799*T"), ("L(C14_LAVES,V:NB,ZR;0)", "-12370+1.028*T")]

# Ti-V-Zr of Cui et al. 2016 (its own Ti-Zr, from Turchanin 2008, is far from RHEA9's)
CUI = VZR_CUI + [("L(LIQUID,TI,ZR;0)", "-21888.76-1.01*T"), ("L(LIQUID,TI,V,ZR;0)", "-174029.31-8.7276*T"),
                 ("L(LIQUID,TI,V,ZR;1)", "-34764.05+4.0897*T"), ("L(LIQUID,TI,V,ZR;2)", "47326.08"),
                 ("L(BCC_A2,TI,ZR:VA;0)", "-48287.53+17.4484*T"), ("L(BCC_A2,TI,V,ZR:VA;0)", "-253783.69+10.9738*T"),
                 ("L(BCC_A2,TI,V,ZR:VA;1)", "7589.27"), ("L(BCC_A2,TI,V,ZR:VA;2)", "80496.47"),
                 ("L(HCP_A3,TI,ZR:VA;0)", "-81673+60.7792*T"), ("L(HCP_A3,TI,ZR:VA;2)", "977.17-11.575*T"),
                 ("L(HCP_A3,TI,V,ZR:VA;0)", "581627.28"), ("L(HCP_A3,TI,V,ZR:VA;2)", "-348585.54"),
                 g("C15_LAVES", "TI", "V", "30000"), g("C15_LAVES", "TI", "ZR", "15000"), g("C15_LAVES", "V", "TI", "30000"),
                 g("C15_LAVES", "ZR", "TI", "15000")] + \
      [(f"L(C15_LAVES,TI:V,ZR;0)", "4086.75+9.5308*T"), ("L(C15_LAVES,V,ZR:TI;0)", "35860.62+12.7268*T")] + \
      [(f"L(C15_LAVES,TI,V:{x};0)", "-36973.73+15.1442*T") for x in ("TI", "V", "ZR")]


def apply(params, text=None):
    """TDB text of RHEA9 with `params` replacing or adding to its parameters. V is added to C14_LAVES when needed."""
    t = text if text is not None else open(RHEA9).read()
    if any("C14_LAVES" in k and "V" in re.split(r"[,:;()]", k) for k, _ in params) and ", V, ZR:CR" not in t[t.index("CONSTITUENT C14_LAVES"):][:90]:
        t, n = re.subn(r"CONSTITUENT C14_LAVES :CR, HF, NB, TA, TI, ZR:CR, HF, NB, TA, TI, ZR: !",
                       "CONSTITUENT C14_LAVES :CR, HF, NB, TA, TI, V, ZR:CR, HF, NB, TA, TI, V, ZR: !", t)
        assert n == 1
        have = {k for k, _ in params}
        extra = [g("C14_LAVES", a, b, "60000") for e in ("CR", "HF", "NB", "TA", "TI", "ZR") for a, b in ((e, "V"), ("V", e))]
        extra.append(g("C14_LAVES", "V", "V", "15000"))
        params = list(params) + [(k, x) for k, x in extra if k not in have]
    new = []
    for k, x in params:
        t, n = re.subn(r"PARAMETER " + re.escape(k) + r"[^!]*!", "", t)
        assert n <= 1, k
        new.append(f"PARAMETER {k} 0.01 {x}; , N !")
    return t + "\n" + "\n".join(new) + "\n"


MODELS = {
    "RHEA9": [],
    "Sun 2024 (published)": VZR_CUI + SUN_SOL + SUN_C15 + SUN_C14,
    "Cui 2016 (published)": CUI,
    "RHEA9 + Cui V-Zr": VZR_CUI,
}

# Ti-V-Zr on the RHEA9 binaries + Cui's V-Zr (fit_tivzr.py): one bcc term, and the Ti solubility of C15
TIVZR_FIT = [("L(BCC_A2,TI,V,ZR:VA;0)", "26000"), g("C15_LAVES", "TI", "ZR", "28500")]
MODELS["A: Nb-V-Zr"] = VZR_CUI + SUN_SOL + SUN_C15 + SUN_C14
MODELS["B: Nb-V-Zr + Ti-V-Zr"] = MODELS["A: Nb-V-Zr"] + TIVZR_FIT
MODELS["B, Laves only for Nb-V-Zr"] = VZR_CUI + SUN_C15 + SUN_C14 + TIVZR_FIT
MODELS["B + Ti in C14"] = MODELS["B: Nb-V-Zr + Ti-V-Zr"] + [g("C14_LAVES", "TI", "ZR", "28500")]
# Adopted in RHEA9 (build/ternary/): Sun's Laves parameters without their solution terms, Ti-V-Zr as above, and a
# liquid term that restores the 1485 K eutectic (liquidus.py)
MODELS["adopted"] = MODELS["B, Laves only for Nb-V-Zr"] + [("L(LIQUID,TI,V,ZR;0)", "13000")]
