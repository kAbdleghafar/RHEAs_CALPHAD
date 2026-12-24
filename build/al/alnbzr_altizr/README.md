# Al–Nb–Zr and Al–Ti–Zr

Sources (user-supplied papers, not stored here):

- **26Ye**: L. Ye et al., *Phase equilibrium and thermodynamic modeling of the Al-Zr-Nb system*, J. Alloys Compd. 1080 (2026) 190801, doi:10.1016/j.jallcom.2026.190801. Tables 2, 3 (measured, `ye26_tielines.csv`), Table 6 (parameters).
- **20Wan**: J. Wang et al., *Thermodynamic assessment of the Ti–Al–Zr system and atomic mobility of its bcc phase*, Calphad 70 (2020) 101801, doi:10.1016/j.calphad.2020.101801. Table 2 (parameters).
- **19Den**: Z.-X. Deng et al., J. Min. Metall. B 55 (2019) 427, doi:10.2298/JMMB181022039D (first assessment; for comparison only: its Al–Zr is 01Wan).
- **22Kah**: Z. Kahrobaee et al., Crystals 12 (2022) 1184, doi:10.3390/cryst12091184, CC BY. Tables 2–6 (measured, `kahrobaee22_tielines.csv`). Newer than both assessments and in conflict with them: with little oxygen the
  equilibrium above 1273 K is B2 + TiAl + ZrAl2, not bcc + Zr5Al3. Zr5Al3 of the Mn5Si3 type is seen only as traces, stabilised by oxygen.

## Rules (written before any new parameter was calculated)

1. The binaries of RHEA10 stay as they are (Al–Zr 20Lon was chosen on binary evidence; 26Ye uses 01Wan, 20Wan uses 15Fis).
2. Published parameters are taken over with the rules of `../almoti_altati/make_rows.py`. The database of 26Ye is first rebuilt with its own binaries and compared with its own measurements.
3. tau2 of 26Ye is the Mn5Si3 type (`index_tau2.py`), i.e. AL3M5_D88 of RHEA10. It is not added as a second phase. The model (Al)3(M)2(M)3 with the DFT energies stays; its published two-sublattice parameters are not used.
4. If the measured diagrams are not reproduced, parameters are fitted **only** to `ye26_tielines.csv` and `kahrobaee22_tielines.csv`, in this order and as few as possible: ternary terms of bcc; solubility of Ti and Nb in ZrAl2 and of Zr
   in TiAl; entropy terms of the D8_8 endmembers (their DFT enthalpies stay).
5. No alloy with four or more elements is calculated before the version is frozen and committed. The refractory superalloys of `../test`, `../test2`, `../test3` are not used for any choice here.
6. Where 20Wan and 22Kah disagree, the measurement with controlled oxygen (22Kah) decides.
