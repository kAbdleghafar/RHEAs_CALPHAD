# The best ML_RHEAs candidates screened again with RHEA9

The files in `../` were made with RHEA6. Since then Mo–Ta, Mo–Ti and Hf–Nb were replaced and Ti–Mo–Ta got a ternary term. This folder repeats the screen with RHEA9 for the
172 alloys of the 3-objective front (which contains the 71 of the shortlist: σy > 1200 MPa, G/B < 0.35). The other 828 alloys were not repeated.

- **The melting range hardly changes** (median −12 K for the solidus).
- **The solvus changes a lot for single alloys** (middle 90 %: −285 to +239 K; calculations stop at 700 K).
- **Shortlist:** 58 of 71 alloys have a single-bcc window of at least 100 K, 69 with RHEA6. 13 are single bcc at 1273 K with either database, but only 9 are the same alloys.

These are predictions; none of the 172 alloys was checked against an experiment here.

`screening_rhea9.csv`: output of `calphad_screen.py`; `compare.py` → `comparison.txt`: the numbers above.
