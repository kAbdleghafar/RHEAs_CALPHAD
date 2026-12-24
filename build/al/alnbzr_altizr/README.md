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

## Result (version 6, replaced by version 7 below)

| | version 5 | version 6 | rebuilt database of the authors |
|---|---|---|---|
| Al–Nb–Zr, 1073 and 1273 K, phase sets right (`v6_nb.txt`) | 11 of 46 | 28 of 46 | 33 of 46 (26Ye) |
| Al–Ti–Zr, 1273–1573 K (`v6_ti.txt`) | 0 of 18 | 8 of 18 | 7 of 18 (20Wan) |

These are the data of the fit, so this is a description, not a test. What is still wrong:
- Al–Nb–Zr: C14 next to Al3Nb and tau1 takes 5–8 % Nb, measured up to 12 %; Al3Zr (L1_2) appears at 1073 K below 25 % Al; bcc splits into two phases at 1273 K for 30–60 % Zr, where one was measured.
- Al–Ti–Zr: at 1273 K the third phase is Ti3Al or hcp where bcc/B2 was measured; TiAl takes up to 4 at.% less Zr than measured.

## Correction (version 7): two errors in version 6, and rule 7

The rerun of the old tests with version 6 gave liquid in the alloys of Kozlík et al. (S1, S2) at temperatures where they are solid. The cause was then looked for **in the two ternary systems only**:

1. **26Ye was rebuilt wrongly.** The orders of its ternary terms had been exchanged (order 1 as Zr, order 2 as Nb), and the printed bcc term 83715.7 **+** 57.9·T is a misprint for **−** 57.9·T. Decided with the paper's own results
   (`primary.py`, `source_melting_*.txt`), not with other alloys:

   | reading of Table 6 | primary phase right (15 as-cast alloys, Table 4) | invariants E2, E3 (paper: 1751, 1699 K) | phase sets |
   |---|---|---|---|
   | orders exchanged, + (version 6) | 10 of 15 | 1866, 1857 K | 33 of 46 |
   | orders exchanged, − | 13 of 15 | 1866, 1857 K | 37 of 46 |
   | orders as printed, + | 12 of 15 | 1758, 1702 K | 38 of 46 |
   | orders as printed, − (**used**) | **15 of 15** | 1758, 1702 K | **39 of 46** |

   With + the alloy Al6Nb61Zr33 would start to melt at 1565 to 1850 K, with − at 2221 K.
2. **Melting of Al–Ti–Zr had not been checked.** The bcc correction of +27100 J/mol, fitted at 1273–1573 K, lowers the solidus of bcc by 65 to 210 K against 20Wan. (That is bcc against liquid alone. With all phases, version 6
   begins to melt at 1691–1711 K in Z4, Z6 and Z7, about 100 K **above** the measurement, and 20Wan at 1670–1736 K. So this was not the cause of the false liquid; error 1 was.)

**Rule 7 (written before any calculation with new parameters).** Melting in the ternary system is part of the check. Measured: Table 7 of 22Kah (DTA, `kahrobaee22_dta.csv`): Z1, Z2, Z5 do not melt up to 1673 K; Z4, Z6, Z7 begin to melt
at 1589, 1587 and 1585 K and are liquid from 1626 K (Z6) and 1640 K (Z7) on. If bcc is corrected, the liquid gets one correction, the same for all three orders, fitted to these temperatures. For Al–Nb–Zr the primary phases of Table 4 are the check.
The fits of rule 4 are repeated with the corrected source. Version 7 is frozen before the old tests are run again. The old tests are not blind, and no value is chosen by them.

### Result of the repeated fit

| parameter | version 6 (withdrawn) | version 7 |
|---|---|---|
| Al3M5_D88, Al:Nb:Zr, J per formula of 8 atoms | −18.93·T | −75000 + 42.8·T |
| Al3M5_D88, L(Al:Nb,Zr:Zr) | −52900 | −65200 |
| bcc and liquid, Al,Nb,Zr | published terms, orders exchanged, wrong sign | published terms, no correction |
| bcc, Al,Ti,Zr, all three orders | +27100 | +27100 (same result) |
| C14, L(Al,Ti:Zr) | −143800 | −143800 (same result) |
| liquid, Al,Ti,Zr, all three orders | no correction | −20000 (−40000 would melt Z2 at 1543 K, measured above 1673 K) |

**Departure from rule 4: the D8_8 term is an enthalpy and an entropy.** The tie-lines (1073, 1273 K) give only its value near 1173 K, −25 kJ. With an entropy term alone the phase melts 300 K too high (eutectic tau1 + sigma + tau2 at 2046 K, 26Ye: 1751 K) and
appears before bcc or sigma in 4 as-cast alloys. Four slopes with the same value at 1173 K were compared (−21.2, 0, +21.5, +42.8 J/K): 31, 31, 31, 33 phase sets and 11, 11, 13, 13 of 15 primary phases. The DFT energy of this endmember is
therefore changed by −9.4 kJ/mol of atoms at 0 K. The assessed Al3Zr5 differs from DFT by a similar term (−11.9 kJ/mol of atoms + 7.7 J/mol/K·T). Nothing is known below 1073 K. The estimate for Ta follows Nb.

| | version 5 | version 6 | **version 7** | authors, rebuilt |
|---|---|---|---|---|
| Al–Nb–Zr: phase sets (`v7_nb.txt`) | 11 of 46 | 28 | **33 of 46** | 39 (26Ye) |
| Al–Nb–Zr: primary phase of as-cast alloys (`v7_melting_nb.txt`) | – | – | **13 of 15** | 15 |
| Al–Ti–Zr: phase sets (`v7_ti.txt`) | 0 of 18 | 8 | **8 of 18** | 7 (20Wan) |
| Al–Ti–Zr: begin of melting of Z4, Z6, Z7 (measured 1589, 1587, 1585 K; `v7_melting_ti.txt`) | 1894, 1863, 1884 | 1691, 1711, 1691 | **1599, 1635, 1599 K** | 1670, 1736, 1670 |

These are the data of the fit, not a test.
