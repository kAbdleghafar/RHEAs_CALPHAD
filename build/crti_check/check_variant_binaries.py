"""
check_binaries9.py for a Cr-Ti variant: all 36 binaries of the variant TDB against their
sources, with Cr-Ti taken from DATASET.

    python check_variant_binaries.py DATASET VARIANT.tdb OUT.csv
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "validation"))
import check_binaries9 as c  # noqa: E402

if __name__ == "__main__":
    ds, tdb, out = sys.argv[1:4]
    if ds.endswith(".tdb"):           # a local (e.g. harmonised) file
        c.REFIT_DIRS["crti"] = os.path.dirname(os.path.abspath(ds))
        c.SELECTION["Cr-Ti"] = ("crti", os.path.basename(ds)[:-4])
    else:
        c.SELECTION["Cr-Ti"] = ("sgte", ds)
    c.main(tdb, os.environ.get("SGTE_DATASETS", "datasets"), os.path.join(HERE, "..", "harmonised"), out)
