"""
Write the refitted Mo-Ti dataset: the SGTE Saunders file (MoTi-98Sau-LB.tdb) with its
LIQUID, BCC_A2 and HCP_A3 interactions replaced by the parameters of fit_timo.py.

    python make_tdb.py SAUNDERS_TDB FIT_JSON OUT_TDB

Also: python make_tdb.py --strip-compounds JIANG_TDB OUT_TDB
writes MoTi-20Jia without its eight DFT-predicted low-temperature compounds (for comparison).
"""
import json
import re
import sys

TAG = "26fit"
HEADER = """$
$ Mo-Ti for RHEA9: refit of N. Saunders (1998) by build/timo_refit/fit_timo.py.
$ LIQUID, BCC_A2 and HCP_A3 interactions refitted to DFT bcc enthalpies of mixing
$ (ML_RHEAs SQS, PBEsol; Marker et al. 2018, PBE) and to the consensus liquidus, solidus and
$ beta transus of the eight Mo-Ti assessments in the SGTE collection. Unaries unchanged.
$"""


def fmt(a, b):
    s = f"{a:+.2f}"
    if abs(b) > 1e-9:
        s += f"{b:+.4f}*T"
    return s


def refit(src, fit_json, out):
    p = json.load(open(fit_json))["parameters"]
    lines = open(src).read().splitlines()
    new = {
        "L(LIQUID,MO,TI;0)": fmt(p["c0"], p["d0"]),
        "L(LIQUID,MO,TI;1)": fmt(p["c1"], 0),
        "L(BCC_A2,MO,TI:VA;0)": fmt(p["a0"], p["b0"]),
        "L(BCC_A2,MO,TI:VA;1)": fmt(p["a1"], 0),
        "L(HCP_A3,MO,TI:VA;0)": fmt(p["e0"], p["f0"]),
    }
    out_lines, seen = [], set()
    for ln in lines:
        m = re.match(r"\s*PAR\w*\s+(L\([^)]*\)),", ln)
        key = m.group(1).replace(" ", "") if m else None
        if key in new:
            out_lines.append(f" PAR  {key},,  {new[key]};,,  N {TAG} !")
            seen.add(key)
            if key == "L(LIQUID,MO,TI;0)" and "L(LIQUID,MO,TI;1)" not in seen:
                out_lines.append(f" PAR  L(LIQUID,MO,TI;1),,  {new['L(LIQUID,MO,TI;1)']};,,  N {TAG} !")
                seen.add("L(LIQUID,MO,TI;1)")
            continue
        out_lines.append(ln)
    missing = set(new) - seen
    if missing:
        raise SystemExit(f"parameters not found in {src}: {missing}")
    text = "\n".join(out_lines)
    text = text.replace("$ Database for Mo-Ti from N. Saunders 1998", HEADER.strip("\n") + "\n$ Based on: Database for Mo-Ti from N. Saunders 1998", 1)
    open(out, "w").write(text + "\n")


def strip(src, out):
    """Drop every TDB command (up to its terminating '!') that names one of the compounds."""
    drop = {"MO9TI", "MO7TI", "MO5TI", "MO4TI", "MO2TI", "MO3TI2", "MOTI", "MOTI2"}
    pat = re.compile(r"\b(" + "|".join(sorted(drop, key=len, reverse=True)) + r")\b")
    keep, cmd = [], []
    for ln in open(src).read().splitlines():
        if not cmd and (ln.lstrip().startswith("$") or not ln.strip()):
            keep.append(ln)
            continue
        cmd.append(ln)
        if "!" in ln:
            block = "\n".join(cmd)
            if not pat.search(block.split("$")[0] if block.lstrip().startswith("$") else block):
                keep.append(block)
            cmd = []
    keep += cmd
    open(out, "w").write("\n".join(keep) + "\n")


if __name__ == "__main__":
    if sys.argv[1] == "--strip-compounds":
        strip(sys.argv[2], sys.argv[3])
    else:
        refit(*sys.argv[1:4])
