"""
Make the archive for Zenodo: all files of the last commit except paper/ (the manuscript is not part of the data record).

    python make_release.py OUT_DIR        writes RHEAs_CALPHAD-VERSION.zip (version from CITATION.cff)
"""
import os, re, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
git = lambda *a: subprocess.run(["git", "-C", H, *a], check=True, capture_output=True, text=True).stdout
if git("status", "--porcelain").strip():
    sys.exit("commit the changes first")
v = re.search(r'^version: "(.+)"', open(os.path.join(H, "CITATION.cff")).read(), re.M).group(1)
out = os.path.join(os.path.abspath(sys.argv[1]), f"RHEAs_CALPHAD-{v}.zip")
git("archive", "--format=zip", f"--prefix=RHEAs_CALPHAD-{v}/", "-o", out, "HEAD", "--", ".", ":(exclude)paper")
print(out, os.path.getsize(out), "bytes, commit", git("rev-parse", "--short", "HEAD").strip())
