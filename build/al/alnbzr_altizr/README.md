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

Detail of rule 2 (written after the rebuilt databases were checked, before any calculation with new parameters). `../almoti_altati/make_rows.py` keeps the published *absolute* energies. That does not work here: in 01Wan **all** Al–Zr
phases, bcc included, are 3–8 kJ/mol of atoms more negative than in 20Lon, and Al3M5_D88 follows 20Lon. What has to stay as published is the distance of the ternary phases to the Al–Zr phases. The difference of the two binaries divided by
x(Al)·x(Zr) is a smooth function φ of x(Al)/(x(Al)+x(Zr)), so (`make_rows_zr.py`):

- solution phases: published ternary terms unchanged (their binary part shifts by x(Al)·x(Zr)·ΔL by itself);
  In Al–Ti–Zr the measured region has x(Al)/(x(Al)+x(Zr)) > 0.6, where the compounds of 15Fis and 20Lon agree (φ ≈ 0) but hcp does not (15Fis is weaker by 1622 + 11.0·T): there the solution phases keep their
  published energies with the 4·D/1·D rule of `make_rows.py`;
- compound endmembers with Al and Zr: + x(Al)·x(Zr)·φ(x(Al)/(x(Al)+x(Zr))) per mole of atoms, φ linear between the Al–Zr compounds, linear in T between 1073 and 1473 K;
- an endmember that RHEA10 already has from a binary or an adopted ternary stays, and the interaction next to it is changed by 2·(shifted source − RHEA10), as in `make_rows.py`;
- left out: tau2 (rule 3); Zr on the Al sites of the Al3M, Al2Ti and Al5Ti2 phases and Nb, Zr on the Al sites of tau1 (energies set by the authors or far above zero, no measured need);
  the interaction Ti–Zr in Al3Zr5 (D8_m) of 20Wan, −154·T, which stabilises exactly the Zr5Al3 that 22Kah traces to oxygen (rule 6).

## What was fitted (`fit.py`, `fit_nb.txt`, `fit_ti.txt`)

With the published parameters alone (first transfer, solution terms of Al–Ti–Zr unchanged) 9 of 46 (Al–Nb–Zr) and 2 of 18 (Al–Ti–Zr) phase sets are right, so rule 4 applies. `fit.py` makes all phases of a measured tie-line touch one common tangent plane
(sampled points and a linear program). Full equilibria (`check.py`) give the scores below.

| parameter | value, J per mole of formula | why |
|---|---|---|
| Al3M5_D88, Al:Nb:Zr | DFT energy − 18.93·T | without it the measured tau2 is about 4 kJ/mol of atoms too unstable |
| Al3M5_D88, L(Al:Nb,Zr:Zr) | −52900 | range of Nb in tau2 (measured 14–24 at.%) |
| bcc, Al,Ti,Zr, all three orders | +27100 on the published terms | B2 ordering of RHEA10 (not in 20Wan) makes bcc too stable |
| C14 (ZrAl2), L(Al,Ti:Zr) | −143800, no T term | 20Wan has −242340 + 129·T; that slope belongs to its bcc + Zr5Al3 equilibrium, which 22Kah traces to oxygen |

One value that is not a fit: Al3Zr in the low-temperature Al3Ti form (AL3TI_LT) has no entropy term in 20Wan and replaced D0_23 in binary Al–Zr at 1500 K. It now stays 1000 J per formula below the D0_22 form at every temperature, as published.

**Departures from rule 4**, both decided during the fit and before any alloy with four elements was calculated:
- Order: for Al–Nb–Zr the D8_8 terms were fitted first and bcc needed nothing. Extra bcc and C14 terms lowered the mean residual from 0.43 to 0.34 kJ/mol but gave 29 instead of 30 right phase sets, so they were left out.
- L(Al:Nb,Zr:Zr) is an interaction, not an entropy term of an endmember. Without it D8_8 has too little Zr and 23 instead of 30 phase sets are right (`fit.py` count).

**Al–Ta–Zr:** no measured diagram was found. The two D8_8 terms of Nb are used for Ta as well, an estimate by analogy.

**D0_19 with Zr:** Zr3Zr is hcp Zr + 25 J/mol of atoms in 20Wan. With the general estimate for pairs without data (40 kJ per formula) D0_19 became stable in alloys **without Al**. The check against RHEA9 found it
(3 of 100 alloys). These pairs now cost 48 kJ per mole of the other metal, as in hcp Zr. 300 alloys without Al, 120 of them with 30–95 % Zr, are now identical to RHEA9.

## Result (version 6)

| | version 5 | version 6 | rebuilt database of the authors |
|---|---|---|---|
| Al–Nb–Zr, 1073 and 1273 K, phase sets right (`v6_nb.txt`) | 11 of 46 | 28 of 46 | 33 of 46 (26Ye) |
| Al–Ti–Zr, 1273–1573 K (`v6_ti.txt`) | 0 of 18 | 8 of 18 | 7 of 18 (20Wan) |

These are the data of the fit, so this is a description, not a test. What is still wrong:
- Al–Nb–Zr: C14 next to Al3Nb and tau1 takes 5–8 % Nb, measured up to 12 %; Al3Zr (L1_2) appears at 1073 K below 25 % Al; bcc splits into two phases at 1273 K for 30–60 % Zr, where one was measured.
- Al–Ti–Zr: at 1273 K the third phase is Ti3Al or hcp where bcc/B2 was measured; TiAl takes up to 4 at.% less Zr than measured.
