"""
Build RHEA9 with another Cr-Ti assessment (test variant, not the release database).

    python build_variant.py DATASET OUT.tdb      e.g. CrTi-02Gho variants/RHEA9_CrTi-02Gho.tdb

DATASET is an SGTE Cr-Ti dataset name or a local .tdb (e.g. ../harmonised/CrTi-24Flo-LBconv.tdb), either on the RHEA9 Laves convention (G(i:i) = 3 GHSER_i + 15000).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import build_rhea9 as b  # noqa: E402

SGTE = os.environ.get("SGTE_DATASETS", "datasets")     # folder with the *.tdb files of the SGTE collection (doi:10.1016/j.calphad.2025.102833)

if __name__ == "__main__":
    ds, out = sys.argv[1:3]
    if ds.endswith(".tdb"):           # a local (e.g. harmonised) file
        b.REFIT_DIRS["crti"] = os.path.dirname(os.path.abspath(ds))
        b.SELECTION["Cr-Ti"] = ("crti", os.path.basename(ds)[:-4])
        b.ORIGINAL[os.path.basename(ds)[:-4]] = "CrTi-24Flo" if "24Flo" in ds else "CrTi-02Gho"
    else:
        b.SELECTION["Cr-Ti"] = ("sgte", ds)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    b.main(SGTE, os.path.join(HERE, "..", "harmonised"), out)
