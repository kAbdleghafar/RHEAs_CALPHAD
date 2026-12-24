# B2 ordering in ternary Al alloys

Why: the bcc phase of version 7 orders at too low temperatures (`../test3/README.md`, `../test2/README.md`: mean −132 K). Those alloys are tests and give no parameter.

## Rules (written before the search and before any comparison)

1. Data: measured order–disorder temperatures (B2 ↔ disordered bcc) of alloys with **Al and two metals** out of Cr, Hf, Mo, Nb, Ta, Ti, V, W, Zr. Accepted: DTA/DSC, neutron or X-ray diffraction at temperature, electrical resistivity, dilatometry.
   Bounds are used as bounds: diffraction *at temperature*, or quenched samples ("B2 after quenching" only shows that B2 is there at room temperature; ordering of these alloys is usually too fast to be suppressed by quenching).
2. Every value goes into `ordering_ternary.csv` with source, method and how it was read (text, table, figure). Alloys with four or more elements are not collected here.
3. Version 7 is compared with all of them before anything is changed (`../test2/ordering.py`: temperature at which the disordered state becomes unstable at fixed composition).
4. A parameter is changed only if a ternary system shows a clear error (more than 50 K on average, the same sign), and only B2 terms of that system. New DFT cells propose the values where nothing is measured. The binaries and the disordered bcc stay as they are.
5. Published assessments with B2 fitted to such data have precedence over own fits.
6. The alloys of `../test`, `../test2`, `../test3` play no part. A new version is frozen before they are calculated again.

# Data (`ordering_ternary.csv`, 36 rows)

| Key | Source | Read from |
|---|---|---|
| Dis22 | B. Distl, doctoral thesis, Ruhr-Universität Bochum, 2022, doi:10.13154/294-9130 | tables 17 and 29; DTA; same value at 1-10 K/min, on heating and on cooling |
| Das03 | K. Das, S. Das, J. Mater. Sci. 38 (2003) 3995, doi:10.1023/A:1026262616194 | abstract and Dis22; nominal compositions |
| Mur92 | K. Muraleedharan et al., Metall. Trans. A 23 (1992) 401, doi:10.1007/BF02801158 | quoted in Dis22 |
| Hou94 | D.-H. Hou, doctoral thesis, Ohio State University, 1994 (osu1487857546385251) | text; compositions from table 3.1 of Ban02 |
| Ban02 | Modeling of the ordering schemes in B2 Nb-Ti-Al alloys, doctoral thesis, Ohio State University, 2002 (osu1486401895211001) | table 3.1 |
| 18Wit | V.T. Witusiewicz et al., J. Alloys Compd. 749 (2018) 1071, supplement | peak labels in the DTA/DSC figures; only the two single-phase bcc alloys |
| 11Wit | V.T. Witusiewicz et al., Intermetallics 19 (2011) 234 | table 7 |
| Kah22 | Z. Kahrobaee et al., Crystals 12 (2022) 1184 | text, quoted there |
| Kai00 | R. Kainuma et al., Intermetallics 8 (2000) 869, doi:10.1016/S0966-9795(00)00016-9 | table 3: compositions with a transition at 1273 K |
| Vas96 | V.K. Vasudevan et al., Scr. Mater. 35 (1996) 1033, doi:10.1016/1359-6462(96)00269-2 | text |

Notes
- The Nb-rich values are indirect: size of the ordered domains after quenching from different temperatures. They are ranges of 80-100 K.
- Contradictions between sources: (a) 18Wit no. 17 (1674 K) against TAM9 and TAM10 of Dis22 (1560, 1558 K) with nearly the same composition; (b) 11Wit no. 24 (Ti-38Al-12Ta, 1793 K) against Das03 (Ti-33Al-17Ta,
  1478 K). (c) About 1670 K was assumed for Ti-25Al-25Nb in older work (no domains after slow cooling from 1673 K); two DTA studies give 1414 and 1442 K. 09Wit fitted to the older statement (Dis22, section 4.3.1.1).
- (d) Vas96 concludes from domain sizes that Ti-22Al-26Nb is ordered up to 1873 K; two DTA studies give 1414 and 1442 K for nearly the same alloy. Kept in the table as disputed, not counted. The Nb-rich values of Hou94 rest on
  the same kind of experiment, but there the domain size drops abruptly at a certain temperature, which Vas96 did not see. They are the weakest values that are counted.
- Not evaluated: neutron data for Ti-44Al-3Mo and -7Mo (bcc composition not known). No measured ordering temperature was found for Al with V, W, Hf or Zr without Ti.
- No ordering was seen in Ti-(40-41)Al-(1.5-1.8)W (Dis22).

# Result for version 7 (`v7.csv`, `v7.txt`)

Difference = calculated - measured, K (to the nearest limit for ranges).

| Al content | Al-Nb-Ti | Al-Mo-Ti | Al-Ta-Ti | Al-Cr-Ti |
|---|---|---|---|---|
| 30-40 % | **+154** (11) | **+127** (4) | +122 (2; +245 and -2) | |
| 22-26 % | +46 (4) | -22 (3) | -32 (3) | **+293** (1) |
| 17-20 %, Ti-rich | | | | **+270** (2) |
| 11-18 %, Nb-rich | **-159** (3) | | | |

**The B2 order of version 7 is not too weak in general. In Ti-rich alloys it is too strong (Al-Cr-Ti at 17-22 % Al, Al-Nb-Ti and Al-Mo-Ti at 30-40 % Al, and the extrapolated Al-Ti point of Kai00, +172 K). It is too weak only in the
Nb-rich alloys with 11-18 % Al.**

Correction: the first version of this section, written before Kai00 was available, said that the error depends on the Al content alone (too weak below about 18 %). The Al-Cr-Ti data contradict this. The error depends on the other metals:
too strong with much Ti, too weak with much Nb.

- The models of 08Wit, 09Wit and 11Wit were made for TiAl alloys with 35-50 % Al. The Al-poor side is an extrapolation.
- A higher B2 energy for every pair would be the wrong correction: it would make the Ti-rich alloys worse.
- In Al-Nb the Al-poor side of the B2 model is a pure assumption (a regular pair energy), and A15 replaces ordered bcc in the binary, so there is room to change it without changing the binary diagram.
- Limits of the evidence: below 17 % Al there are only Nb-rich alloys, measured indirectly. For Mo and Ta there is nothing below 22 % Al. DFT cells with little Al can fill this gap.

Rule 4 is met for Al-Cr-Ti and Al-Nb-Ti (clear error, with opposite signs at low and high Al, so a mean over the whole system would hide it). Nothing has been changed in the database yet.

    python compare.py DB.tdb [OUT.csv]
    python trend.py DB.tdb

# DFT cells with little Al (rules written before the first calculation)

Question: how large is the energy gain of B2 order at 12.5 and 25 % Al, compared with 50 % Al, for Al in Nb, Ti, Mo, Ta and Zr? The models take it from alloys with much Al.

**Cells** (`dft_low_al.py`). Settings as in `../dft/make_inputs.py` (PBE, same PAW files, ideal bcc positions, no relaxation: bcc Ti and Zr would collapse). Volume at each composition from the parabola through
the calculated volumes of X, X3Al and XAl; the same volume for all arrangements of one composition.

| Name | Atoms | Al | Arrangement |
|---|---|---|---|
| `c16_1` | 16 | 1 | reference |
| `c16_100`, `c16_110`, `c16_111` | 16 | 2 | both on the same simple cubic sublattice (weights 3, 3, 1): ordered |
| `c16_o` | 16 | 2 | on different sublattices (all 8 positions are equivalent): not ordered |
| `c8_1` | 8 | 1 | reference |
| `c8_s` | 8 | 2 | same sublattice (all 3 positions are equivalent) |
| `c8_o` | 8 | 2 | different sublattices (all 4 positions are equivalent) |

**Evaluation.** With E_ref = 2 E(1 Al) - E(0 Al), S = n_s (<E_same> - E_ref) and O = n_o (E_diff - E_ref) (n_s, n_o = 7, 8 or 3, 4), the energy per atom at site fractions x + d and x - d is
E(x) + (S - O) d^2 / 2. The factor K(x) = (S - O)/2 is compared with the same second derivative of H in the database. K < 0: order is favoured.

**Use**
1. DFT is used for the *change* of K with the Al content and for systems without measurements, not for the absolute ordering temperature.
2. The measured temperatures of `ordering_ternary.csv` decide. If DFT and measurements disagree for Al-Nb-Ti, the measurements win and DFT is not used for Mo, Ta and Zr either.
3. Only ordered (B2) terms are changed. Disordered bcc and with it all compounds and the liquid stay. Binary diagrams must stay as they are (`../check_binaries10.py`), ternary scores must not get worse.
4. No alloy with more than two metals besides Al is looked at for the choice.

**Settings after a test on Nb with 25 % Al** (departure from the settings above, decided on accuracy and time before the other metals were calculated): 45/360 Ry in place of 60/650 Ry and a 7 x 7 x 7 mesh for the 8-atom cells (9 x 9 x 9
before). Same minus different sublattice: 6.8 kJ per cell against 7.3; K = 2.6 against 4.1 kJ/mol. All cells and the one-atom references then use the cheap settings
(`sed` of the inputs: k-mesh, mixing 0.7, convergence 1e-6 Ry).

## Result (40 cells, `dft_low_al.csv`, outputs in `outputs/`)

K in kJ/mol, negative = order favoured:

| Al with | 12.5 % Al | 25 % Al | 50 % Al | version 7 at 1273 K |
|---|---|---|---|---|
| Ti | -45 | -17 | -29 | -27 to -36 |
| Zr | -65 | -18 | -50 | -36 |
| Nb | -35 | +3 | +47 | -27 |
| Ta | -5 | +17 | +70 | -27 |
| Mo | +143 | +86 | +54 | 0 |

At 12.5 % Al the value is a small mean of large numbers: for Nb the energy of an Al pair on the same sublattice lies between -11 and +26 kJ depending on the distance, and K rests on a difference of 7 kJ. Check for Nb with a 9 x 9 x 9 mesh (`outputs/k9`): K = -34.9 instead of -35.2, every pair energy within 0.4 kJ. The change of sign between 12.5 and 25 % Al is not a numerical error of the mesh.

**Rule 2: comparison with the measurements** (`dft_vs_measured.py`, `dft_vs_measured.csv`). The measured temperature gives an effective K = -R T / (2 x (1 - x)).

| Alloys | Al, % | K measured | K version 7 | K from DFT |
|---|---|---|---|---|
| Al-Nb-Ti, Nb-rich | 11-18 | -43 | -35 | -30 |
| Al-Nb-Ti | 22-26 | -32 | -33 | -13 |
| Al-Nb-Ti | 30-40 | -28 | -30 | -13 |
| Al-Cr-Ti | 17-22 | -34 | -41 | (no cells) |
| Al-Ta-Ti | 22-26 | -35 | -34 | -9 |
| Al-Ta-Ti | 30-40 | -30 | -32 | -9 |
| Al-Mo-Ti | 22-26 | -38 | -37 | +18 |
| Al-Mo-Ti | 30-40 | -28 | -30 | -7 |

- Direction: DFT and the measurements both say that order is stronger at low Al. Level: DFT is too weak by about 15 kJ/mol in all Al-Nb-Ti alloys, that is 350-1100 K in the ordering temperature. For Al-Mo-Ti it gives no order at all at 25 % Al, against
  three measured temperatures near 1690 K (the simple weighting of two metals is doubtful there). Relaxation, vibrations and the interaction between the two metals are missing in the DFT numbers.
- The rule gave no number for "disagree". An error of 15 on a measured value of 26-51 kJ/mol is taken as disagreement. **Therefore no B2 parameter is taken from DFT**, neither for Nb nor for Mo, Ta and Zr.
- By-product of the comparison: the measured K of Al-Nb-Ti and Al-Cr-Ti lies near one curve, from -51 at 11 % Al over -38 at 17 % and -31 at 25 % to -26 at 38 %. Version 7 is flatter in Al-Nb-Ti (-38 to -29) and too strong in Al-Cr-Ti. The
  correction can be made from measurements alone in these two systems. For Al with Ta and Mo there are measurements only above 22 % Al, for Al-Zr only a lower bound: there, little Al stays an extrapolation.

# Version 8: correction of B2 in Al-Nb-Ti and Al-Cr-Ti (rules written before the first fit)

1. **Data:** only `ordering_ternary.csv`, kinds "exact" and "range", systems Al-Nb-Ti (18) and Al-Cr-Ti (3). The disputed and the extrapolated values are not counted. No DFT value, no alloy with more than two metals besides Al.
2. **What may change, in this order:**
   (a) ternary B2 terms of the two systems (one sublattice with two elements and the other with the third; three elements on one sublattice);
   (b) only if (a) cannot bring a group of `compare.py` below 50 K mean error: the terms `L(Al,Nb:Al)` and `L(Al,Nb:Nb)`, because B2 in Al-Nb is metastable and its values are an assumption of 09Wit.
   Al-Ti, Al-Cr and all other binary B2 terms, disordered bcc, compounds and liquid stay.
3. **Number of parameters:** at most 3 changes in Al-Nb-Ti and 1 in Al-Cr-Ti (three points at one temperature carry no more); no new temperature dependence. One more parameter only if it lowers the weighted error by at least 25 %.
   No change larger than 60 kJ/mol.
4. **Weights:** the groups of `compare.py` (Nb-rich 11-18 %, 22-26 %, 30-40 % Al) count equally. The error is the distance to the nearest limit of the measured range.
5. **Al-Cr-Ti:** the published B2 set of Wang (Birmingham 2012, Ti-Al-Cr-V) is compared too. It replaces Al-Ti as a whole, so it can be used only if it describes Al-Nb-Ti as well.
6. **Conditions for adoption, all needed:**
   - nine Al binaries unchanged, without B2 (`../check_binaries10.py`) and with B2 allowed (Al-Nb, Al-Ti, Al-Cr: phase sets and Gibbs energy);
   - ternary phase sets: sum over the four temperatures not lower than in version 7 for Al-Nb-Ti, Al-Cr-Ti, Al-Cr-Nb, Al-Mo-Ti, Al-Ta-Ti, Al-Nb-Zr and Al-Ti-Zr;
   - mean absolute error of the ordering temperature lower in both systems, no group worse;
   - leave-one-out error of Al-Nb-Ti below the error of version 7;
   - extrapolation: nowhere in the two ternaries (Al up to 50 %) an ordering temperature more than 100 K above the maximum of version 7.
7. If the conditions fail, version 7 stays and the failure is reported. If they hold: version 8 is written, committed and only then compared with the old test alloys. Nothing is tuned after that.

**Addition to condition 6, after the first fit and before the calculation it describes.** The old ternary scores are calculated without ordering, so no B2 term can change them: the condition on them is empty. In its place, with B2 allowed:
the annealed alloys of `annealed_ternary.csv` (Al-Nb-Ti: Dis22, tables 11-14, 1273-1573 K, EPMA and X-ray diffraction; Al-Cr-Ti: Kai00, table 1, 1273 K). Version 8 must not have fewer right phase sets and no larger mean error of the Al content
of bcc than version 7 in either system. The order state of bcc (cI2 or cP2 after quenching) is reported, and counts as evidence only as "not ordered at the annealing temperature" where cI2 is given.

**Fit** (`fit_v8.py`; second derivative of G against order, linear in the B2 terms, checked within 2 K against `../test2/ordering.py`)

| System | Change (J/mol) | Mean absolute error before | after | leave one out |
|---|---|---|---|---|
| Al-Nb-Ti (18) | `L(Al,Ti:Nb)` = -26800, `L(Nb,Ti:Al)` = +6900 | 133 K | 26 K | 30 K |
| Al-Cr-Ti (3) | `L(Al,Ti:Cr)`: 23400 -> -11400 (-12.5 T kept) | 279 K | 38 K | 48 K |

- By group (Al-Nb-Ti, mean absolute): Nb-rich 159 -> 27 K, 22-26 % Al 52 -> 19 K, 30-40 % Al 155 -> 29 K. With all Nb-rich alloys left out, the fit to the others predicts them within 29 K; the terms hardly change (-27.0, +6.8 kJ/mol).
- Step (b) was not needed: Al-Nb is untouched. A third term lowers the weighted error from 29 to 20 K only at the allowed limit of 60 kJ/mol, all others by less than 25 %: not used.
- Wang's set (Birmingham 2012): +73 and +172 K in Al-Cr-Ti, -201 K for the Nb-rich alloys: not used.
- Extrapolation: maximum in Al-Nb-Ti 1608 K (version 7: 1717 K), in Al-Cr-Ti 1584 K (1685 K).

**What the check of the annealed alloys showed (2026-12-24)**
1. `../test/robust.py` could miss a stable ordered phase: the coarse sample underestimates the driving force of alpha2-Ti3Al by up to 1100 J/mol, the tolerance was 200. Repaired (`driving()`). Repeated for version 7: Al-Ti-Zr 7 instead of 8 of 18, Al-Nb-Zr 33 of 46 as before, and no change in the tests of `../test`, `../test2` and `../test3`.
2. Version 7 describes Al-Nb-Ti badly above 30 % Al, whatever B2 does. Two known gaps of the first build (`../README.md`) are the reason: the Nb terms of gamma-TiAl, Al2Ti, Al5Ti2 and Al5Ti3 were left out, and the ternary terms were not
   adjusted to our Nb-Ti interaction, as it was done later in all other ternaries.

**Extension of version 8, decided after trial calculations of this check and therefore not blind:** the left-out terms are added as printed (`../alnbti/make_rows_gamma.py`), and the ternary terms of bcc, hcp and liquid get the usual adjustment
(`../alnbti/shift_nbti.py`). Nothing is fitted to the annealed alloys. Neither changes the ordering temperature at a given composition or any binary.

## Outcome: the B2 terms are not adopted, Al-Nb-Ti is completed (version 8)

Annealed alloys with B2 allowed (`check_annealed.py`; `annealed_v7.csv`, `annealed_v8.csv`, `annealed_b2_trial.csv` = version 8 with the fitted B2 terms):

| | Version 7 | version 8: Al-Nb-Ti completed | the same with the fitted B2 terms |
|---|---|---|---|
| Al-Nb-Ti, right phase sets of 52 | 9 | **32** | 26 |
| 1273 / 1373 / 1473 / 1573 K (15, 16, 12, 9) | 2, 3, 2, 2 | 9, 9, 8, 6 | 8, 6, 7, 5 |
| Al-Nb-Ti, mean absolute error of Al in bcc, at.% (alloys) | 2.6 (3) | 1.75 (15) | 1.1 (8) |
| bcc measured as not ordered at the annealing temperature, of 14 | 8 | 8 | **13** |
| Al-Cr-Ti, right phase sets of 7 | 5 | 5 | 4 |
| Al-Cr-Ti, mean absolute error of Al in bcc, at.% | 0.5 | 0.5 | 1.1 |

- The fitted B2 terms give the right ordering temperatures. The 14 states "not ordered" are no independent proof: 8 belong to alloys whose DTA values are in the fit; for the other 6 (TAN1-TAN3) version 7 and the fit are equally good (5 of 6). But they fail condition 6 in both systems: fewer right phase sets. **They are not in the database.**
- Reason: the authors fitted the Gibbs energy of bcc *including* an ordering energy that is too large. Weaker order makes bcc less stable than alpha, alpha2 and gamma. The disordered part would have to take over the lost energy at the same time. Rule 2
  forbids that, so it needs new rules and is a separate step. Another Cr term (`L(Al,Cr:Ti)`) gives the same result (4 of 7).
- Version 8 = version 7 + 36 published terms of 09Wit (Nb in gamma, Al2Ti, Al5Ti2, Al5Ti3, Al3Ti, D0_22) + the adjustment of the ternary terms to our Nb-Ti. Ordering temperatures as in version 7. The low-temperature phases O1, O2 and Al3NbTi4 are still missing.

**Regression checks of version 8 (before any test alloy):** nine binaries as before; 300 random alloys without Al: difference 0; Al-Cr-Nb 24 of 26; Al-Nb-Zr 33 of 46 with both versions (same phases at every point); reactions of 09Wit:
L = gamma + Al3M + sigma at 1831 K within 0.2 at.% except Nb-Ti in Al3M and sigma. All changed terms contain Nb, so Al-Cr-Ti, Al-Mo-Ti, Al-Ta-Ti and Al-Ti-Zr cannot change. With the repaired `robust.py`, Al-Ti-Zr is 7 of 18 (before: 8).

# Version 9: B2 and disordered bcc changed together (rules written before the first calculation)

Idea: the assessments fitted the *total* Gibbs energy of bcc to the phase diagram, with too much of it in the ordering part. The B2 terms get the values that fit the measured ordering temperatures, and the disordered part takes over what the
ordering part loses, so that the total stays as it was.

1. **B2 terms:** exactly the values of the trial above, no new fit: `L(Al,Ti:Nb)` -26800, `L(Nb,Ti:Al)` +6900, constant of `L(Al,Ti:Cr)` changed by -34800.
2. **Disordered bcc:** a ternary term with three orders, each a + b T, is added in Al-Nb-Ti and in Al-Cr-Ti (6 numbers for each system). It is fitted to the calculated difference
   D(x, T) = G(bcc at its best order, version 8 terms) - G(the same, new terms), at fixed composition, 10-45 % Al, all ratios of the two metals with at least 3 % of each, 1173-1973 K. **No measured phase and no test alloy enters.**
3. No second attempt with another form of the term after the conditions have been calculated.
4. **Conditions, for each system on its own:**
   - ordering temperatures as in the trial (they cannot change by rule 2, checked);
   - annealed alloys: right phase sets not fewer than version 8 (Al-Nb-Ti 32 of 52, Al-Cr-Ti 5 of 7), mean absolute error of Al in bcc not more than 0.2 at.% larger;
   - melting: solidus and liquidus of bcc alloys on a grid (10-45 % Al) change by less than 20 K; the reactions of 09Wit with liquid stay within 10 K of version 8;
   - binaries and Al-free alloys unchanged; Al-Cr-Nb not below 24 of 26; ternaries without the pair Al-Nb-Ti or Al-Cr-Ti cannot change.
5. A system that fails keeps its version 8 terms. If at least one passes: version 9 is written, committed and only then compared with the old test alloys. If both fail, version 8 stays.
6. After that the study of the Al-Ti-Nb-Zr-Ta system of 2026 (not looked at so far) is the blind test. **Correction (2026-12-24): wrong.** That study is Kozlík et al., test A of `../test`, used since the first version. The blind test is `../test4`, with other alloys.

## Result of version 9: both systems fail one or two conditions, version 8 stays

Difference D between -830 and +930 J/mol (Al-Nb-Ti) and down to -1500 J/mol (Al-Cr-Ti); the term a + b T leaves 127 and 166 J/mol (rms). The full Gibbs energy of bcc agrees with the intended one within 1 J/mol at 18 points
(`compensate_v9.py`, `compensation_v9.csv`, `apply_v9.py`; the tables of the database are not changed).

| Condition | Al-Nb-Ti | Al-Cr-Ti |
|---|---|---|
| Mean absolute error of the ordering temperature (version 8 -> trial) | 133 -> 26 K: met | 279 -> 38 K: met |
| Annealed alloys, right phase sets (`annealed_v9_trial.csv`) | 32 -> 32 of 52: met | 5 -> 5 of 7: met |
| Al in bcc, mean absolute error, at.% | 1.75 -> 1.04: met | 0.53 -> 0.80, limit +0.2: **not met** |
| Solidus / liquidus, largest change (`melting_v9_trial.txt`) | 44 / 38 K, limit 20: **not met** | 18 / 13 K: met |
| Reactions with liquid | L + A15 = bcc + sigma: bcc too stable, **not met**; the other two within 10 K | (not applicable) |

- The idea works: with the compensation the phases stay as good as in version 8 (without it 26 of 52 and 4 of 7) and the ordering temperatures are right.
- Reason for the failure in Al-Nb-Ti: the fit ends at 1973 K. The Nb-rich alloys melt at 2300-2550 K, where D is zero, but the straight line in T goes on and makes bcc too stable. For Ti-rich alloys (up to about 45 % Nb with 30-40 % Al)
  the change is at most 15-20 K.
- Al-Cr-Ti: the straight line leaves up to 370 J/mol at 1273 K, the temperature of the seven alloys.
- By rule 3 there is no second attempt with another form within version 9. Regression checks and old test alloys were not calculated.

# Version 10: last attempt (rules written before the first calculation)

This is a second try at the limits that version 9 missed, and its results are known. The paper has to say so.

1. B2 terms: as in version 9, unchanged.
2. Disordered bcc: the ternary term with three orders as in version 9, each a + b T + c f(T), fitted (unweighted least squares) to the same difference D(x, T), at the same compositions, but from 1173 to 2600 K.
3. f(T) is T^2, T ln T or 1/T: the one with the smallest rms of what is left of D, the same f for both systems (sum of the two mean squares). This choice uses D only and is made before any condition is calculated.
4. The conditions and limits are those of version 9, rule 4, without any change; each system on its own. The changes are measured against version 8.
5. A system that fails keeps its version 8 terms. If at least one passes: regression checks, then the version is written and committed, and only then compared with the old test alloys. If both fail, version 8 is the final Al version.
6. **There is no version 11 for this correction**, whatever the result. The weakness is then reported as a limit of the database.

## Result of version 10: Al-Nb-Ti passes and is adopted, Al-Cr-Ti fails and keeps its version 8 terms

What is left of D (rms, J/mol, Al-Nb-Ti / Al-Cr-Ti): T^2 92 / 111, T ln T 91 / 105, **1/T 89 / 92** (chosen by rule 3). Parameters: `apply_v10.py`; fit: `compensate_v10.py`, `compensation_v10.csv`.

| Condition | Al-Nb-Ti | Al-Cr-Ti |
|---|---|---|
| Mean absolute error of the ordering temperature (version 8 -> trial) | 133 -> 26 K: met | 279 -> 38 K: met |
| Annealed alloys, right phase sets (`annealed_v10.csv`) | 32 -> 32 of 52: met | 5 -> 4 of 7: **not met** |
| Al in bcc, mean absolute error, at.% | 1.75 -> 0.96: met | 0.53 -> 0.80, limit +0.2: **not met** |
| Solidus / liquidus, largest change (`melting_v10.txt`) | 6 / 6 K: met | 6 / 3 K: met |
| Reactions with liquid, solved exactly (`reactions_v10.py`, `.txt`) | L + A15 = bcc + sigma +4.8 K; L + bcc + sigma = gamma **-9.7 K**; L = gamma + Al3M + sigma 0.0 K; limit 10: met | (not applicable) |

- The second reaction passes with only 0.3 K to spare (9.67 K with three random starts). The first check used steps of 10 K and could not decide it, so the reactions were solved exactly; this was done after the other results were known.
  The temperature moves away from the paper: 2012 K in 09Wit, 1974 K in version 8, 1964 K in version 10. The offset of 38 K was already in version 8 and had not been seen with the steps of `../check_alnbti.py`.
- For the version 9 trial the exact values are +14.9, -10.7 and 0.0 K: two reactions outside the limit, not one as written above.
- Same number of right phase sets, but not the same alloys: 4 gained, 4 lost. The disordered alloys that are calculated as disordered: 13 instead of 8 of 14.
- **Range:** fitted from 1173 to 2600 K. Below, the 1/T term is an extrapolation; the total energy of bcc differs from version 8 by up to 0.54 kJ/mol at 1173 K and 1.0 kJ/mol at 873 K (10-40 % Al).
- Regression checks: only bcc L(Al,Nb,Ti) and the two B2 terms differ from version 8 (all parameters compared numerically at three temperatures); nine binaries as before; 300 alloys without Al difference 0; Al-Cr-Nb 24 of 26; Al-Nb-Zr 33 of 46
  and Al-Ti-Zr 7 of 18, identical results.
- Al-Cr-Ti stays with B2 too stable by about 280 K at 17-22 % Al. By rule 6 this correction ends here.
