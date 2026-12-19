"""Marker's Ti-Nb-Ta ternary excess with their Ti0.5Nb0.5 SQS energy replaced by the PBE value
computed here (dft_relax/results.csv, relative to hcp Ti), or left out.
Usage: python marker_corrected.py MARKER_CSV DFT_RELAX_RESULTS OUT_TXT"""
import sys

from dft_ternary import fit, load_marker


def main(marker, results, out):
    vals = {}
    for line in open(results):
        if line.startswith("# TiNb_"):
            name = line.split(":")[0][2:]
            vals[name] = float(line.split("bcc Nb")[1].split("kJ")[0])
    mk = load_marker(marker)
    i = mk.index[mk.label == "Ti0.50Nb0.50"][0]
    cases = [("as published (8.54)", None), (f"PBE here, full relaxation ({vals['TiNb_full']:.2f})", vals["TiNb_full"]),
             (f"PBE here, volume only ({vals['TiNb_vol']:.2f})", vals["TiNb_vol"]), ("point left out", "drop")]
    L = []
    for tag, val in cases:
        d = mk.drop(i) if val == "drop" else mk.copy()
        if isinstance(val, float):
            d.loc[i, "E"] = val
        for l2 in (False, True):
            c, se, _ = fit(d, tern="T0", l2_timo=l2)
            L.append(f"{tag:40s} {'+L2(Ti-Nb)' if l2 else '          '}  T = {c['T']*1000:8.0f} +- {se['T']*1000:6.0f} J/mol")
    txt = "\n".join(L)
    print(txt)
    open(out, "w").write(txt + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])
