"""
DFT test variant of a binary TDB: add dW (kJ/mol, the regular-solution pair correction that
the ML_RHEAs SQS energies ask for, ../mota_refit/dft_sqs_after/pair_corrections.csv) to the
bcc L0, i.e. to its enthalpy part only (the temperature dependence is unchanged), or with
--keep-at T*: also add -dW/T* to its T coefficient, so that L0(T*) is unchanged (the DFT
enthalpy is reconciled with the phase diagram at T* through an excess entropy).

    python make_variant.py SRC_TDB A-B dW_kJ OUT_TDB [--keep-at T]
"""
import re
import sys


def main(src, system, dw, out, keep=None):
    a, b = sorted(system.upper().split("-"))
    dw = float(dw) * 1000.0
    txt = open(src, encoding="latin-1").read()
    pat = re.compile(r"(PAR\w*\s+L\(BCC_A2,%s,%s:VA;0\),,\s*)" % (a, b))
    m = pat.search(txt)
    if not m:
        raise SystemExit(f"L(BCC_A2,{a},{b}:VA;0) not found in {src}")
    add = f"{dw:+.1f}"
    if keep:
        add += f"{-dw / float(keep):+.4f}*T"
    txt = txt[:m.end()] + add + txt[m.end():]
    open(out, "w").write(txt)


if __name__ == "__main__":
    args = sys.argv[1:]
    keep = args[args.index("--keep-at") + 1] if "--keep-at" in args else None
    main(*args[:4], keep=keep)
