"""
Write the refitted Mo-Ta dataset: the SGTE Landolt-Boernstein file (MoTa-91Kau-LB.tdb) with its
LIQUID and BCC_A2 interactions replaced by the parameters of fit_mota.py. The metastable FCC_A1
and HCP_A3 interactions (Cui 1999, as in the LB file) and the unaries are unchanged.

    python make_tdb.py KAUFMAN_LB_TDB FIT_JSON OUT_TDB
"""
import json
import re
import sys

TAG = "26fit"
HEADER = """$
$ Mo-Ta for RHEA9: refit by build/mota_refit/fit_mota.py of the LIQUID and BCC_A2
$ interactions to DFT bcc enthalpies of mixing (ML_RHEAs SQS, PBEsol; Marker et al. 2018,
$ PBE), to the bcc excess Gibbs energy at 1200 K of the three temperature-dependent
$ assessments (Xiong 2004, Rajkumar 2020, Zhang 2022) and to the consensus liquidus and
$ solidus of the six Mo-Ta assessments in the SGTE collection. Unaries, FCC_A1 and HCP_A3
$ as in the Kaufman 1991 LB file.
$"""


def fmt(a, b):
    s = f"{a:+.2f}"
    if abs(b) > 1e-9:
        s += f"{b:+.4f}*T"
    return s


def refit(src, fit_json, out):
    p = json.load(open(fit_json))["parameters"]
    new = {"L(LIQUID,MO,TA;0)": fmt(p["c0"], p["d0"]), "L(LIQUID,MO,TA;1)": fmt(p["c1"], 0),
           "L(BCC_A2,MO,TA:VA;0)": fmt(p["a0"], p["b0"]), "L(BCC_A2,MO,TA:VA;1)": fmt(p["a1"], 0)}
    out_lines, seen = [], set()
    for ln in open(src).read().splitlines():
        m = re.match(r"\s*PAR\w*\s+(L\([^)]*\)),", ln)
        key = m.group(1).replace(" ", "") if m else None
        if key in new:
            out_lines.append(f" PAR  {key},,  {new[key]};,,  N {TAG} !")
            seen.add(key)
            continue
        out_lines.append(ln)
    if set(new) - seen:
        raise SystemExit(f"parameters not found in {src}: {set(new) - seen}")
    text = "\n".join(out_lines)
    anchor = "$ Database for Mo-Ta from L. Kaufman 1991"
    assert anchor in text
    text = text.replace(anchor, HEADER.strip("\n") + "\n$ Based on: " + anchor[2:], 1)
    text = text.replace("  Null   'Unknown source'",
                        "  Null   'Unknown source'\n  26fit  'This work: RHEAs_CALPHAD build/mota_refit/ (2026); Mo-Ta'", 1)
    open(out, "w").write(text + "\n")


if __name__ == "__main__":
    refit(*sys.argv[1:4])
