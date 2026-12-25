"""
Build RHEA9 with another Mo-V (or V-W) assessment (test variant, not the release database).

    python build_variant.py PAIR DATASET OUT.tdb      e.g. Mo-V MoV-21Yan variants/RHEA9_MoV-21Yan.tdb
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import build_rhea9 as b  # noqa: E402

SGTE = os.environ.get("SGTE_DATASETS", "datasets")     # folder with the *.tdb files of the SGTE collection (doi:10.1016/j.calphad.2025.102833)

if __name__ == "__main__":
    pair, ds, out = sys.argv[1:4]
    assert pair in b.SELECTION
    b.SELECTION[pair] = ("sgte", ds)
    b.main(SGTE, os.path.join(HERE, "..", "harmonised"), out)
