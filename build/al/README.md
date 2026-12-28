# Aluminium as a tenth element

**Status (25 December 2026): version 11 is the final version of this work, released as `database/RHEA10-SGTE.tdb`. The paper describes it (sections 2.7, 3.7, 4.5, S10 and S11) as a tested first extension.**

| Question | Result | File |
|---|---|---|
| Measured phase sets of nine ternary systems (mostly the data of the fits) | 57 of 248 without ternary terms, 151 with version 11 (153 with the search used until 2026-12-24, see "Better search" at the end) | `ternary/summary.csv` |
| Alloys with four or more elements: single-phase bcc or not | 79 of 108 states; 66 when first calculated; always "multiphase": 69 | `pooled_v11.txt`, `pooled_first.txt` |
| The same states without the ternary terms | 64 of 108; with them 79 (exact McNemar p = 0.006); last two sets 14 against 22 of 30 | `pooled_stats.txt`, `ternary/noternary_pooled.csv` |
| Is 79 better than always "multiphase" (69)? | not significantly (p = 0.17); resampling the 16 alloy systems gives −0.10 to +0.33 | `pooled_stats.txt` |
| Whole phase set, always "one disordered bcc phase" | 36 of 93 (version 11: 42) | `whole_baseline.txt` |
| B2 present | found in 3 of 22 states, no false alarm in 10 | `b2_v11.txt` |
| B2 ordering temperature | Al-Nb-Ti (fit) 27 K, Al-Ta-Ti 68 K, Al-Mo-Ti 82 K, Al-Cr-Ti 278 K; alloys with more metals -153 K on average | `b2_order/v11.txt`, `test2/v11_ordering_result.txt` |

The rest of this file is the record of the work in the order in which it was done.

**Goal.** An extension of RHEA9 for alloys with up to about 25 at.% Al. The result is a separate file. RHEA9 stays as it is: without Al both must give the same phases. (Since the repair of 2026-12-28 they do from 500 to 2700 K.)

**Why Al matters most.** Refractory superalloys (for example AlMo0.5NbTa0.5TiZr) take their strength from a fine mixture of bcc and B2, and Al is the element that forms B2. The database is only useful for
them if it predicts B2 and the bcc + B2 field, not just the number of phases. This is a main criterion of the extension, not a side check.

## What exists

- The SGTE collection (Hallstedt 2025, CC BY 4.0), the source of RHEA9, has 52 datasets for the nine Al binaries. 51 of them use the same element functions as RHEA9
  (`AlCr-87Sau` does not), so they can be merged without changes to the elements.
- On the metal-rich side the assessments mostly agree (`al_solubility.txt`): the bcc boundary at 1473 K is at 43–47 at.% Al in Cr, 9–10 in Nb and 47–52 in V. The spread is larger for
  Mo (3–8), Ta (0–4), W (9–14) and Zr (16–21). For Hf there is one assessment only.
- B2 ordering is described for Al–Cr, Al–Mo, Al–Nb and Al–Ti only. In the compilation of Borg et al. (2020) 59 alloy and route entries (44 alloys, nearly all 5–25 at.% Al) contain Al, and
  18 of these are reported with B2. B2 therefore has to be modelled for all nine pairs.
- RAPTOR, the other open set of databases for the nine elements, has no Al.

## Open problem seen before any test

The bcc interaction of Al–Ta is close to zero (−0.6 kJ/mol in AlTa-10Wit, +7.4 in AlTa-96Du-LB), that of Al–Nb is −95 kJ/mol, and Al–V −89. Ta dissolves so little Al that the
binary phase diagram hardly tests this number, but it matters in alloys that contain Ta and Al. DFT decides whether it is plausible (`dft/`).

## Rules, written before the comparison with measured alloys

1. **One assessment per binary, chosen on binary evidence only:** agreement with the other assessments on the metal-rich side, a B2 description, and the same model family in several
   binaries (Witusiewicz et al. treated Al–Cr, Al–Nb, Al–Ta and Al–Ti alike). The measured alloys play no part in the choice.
2. **B2:** ordering energies of the pairs without a description come from the DFT cells in `dft/`. The four described pairs are the check of that procedure.
3. **DFT proposes, phase equilibria decide.** A bcc interaction is changed only if DFT contradicts it clearly and the binary phase diagram stays as good as before.
4. **Checks before use:** the nine binaries are reproduced, and all RHEA9 results without Al stay the same.
5. **Test:** the Al alloys of Borg et al. in heat-treated and as-cast states, with the class rule used for RHEA9 (single bcc or more than one phase); B2 is scored on its own. An alloy that is
   only B2 counts as single-phase. No parameter is fitted to these alloys.
6. Ternary interactions with Al are not included at first. If the test shows that they are needed, this is reported, and parameters are taken only from ternary measurements.

## Ternary systems with Al: sources

| system | paper | status |
|---|---|---|
| Al–Cr–Ti | V.T. Witusiewicz et al., J. Alloys Compd. 644 (2015) 939, doi:10.1016/j.jallcom.2015.04.231 | parameters from its supplementary file; used from version 3 on (`alcrti/`) |
| Al–Nb–Ti | V.T. Witusiewicz et al., J. Alloys Compd. 472 (2009) 133 (part IV of the series Al–B–Nb–Ti) | parameters printed in Appendix A; used |
| Al–Cr–Ta | X. Xia et al., J. Alloys Compd. 980 (2024) 173607, doi:10.1016/j.jallcom.2024.173607 | parameters from its Table 2; used from version 5 on (`alcrta/README.md`) |
| Al–Ta–Ti | V.T. Witusiewicz et al., Intermetallics 19 (2011) 234, doi:10.1016/j.intermet.2010.10.002 | parameters from its supplementary file; used from version 4 on (`almoti_altati/`) |
| Al–Mo–Ti | V.T. Witusiewicz et al., J. Alloys Compd. 749 (2018) 1071, doi:10.1016/j.jallcom.2018.03.283 | parameters from its supplementary file; used from version 4 on (`almoti_altati/`) |
| Al–Nb–Zr | L. Ye et al., J. Alloys Compd. 1080 (2026) 190801, doi:10.1016/j.jallcom.2026.190801 | parameters from its Table 6, two terms fitted to its measured tie-lines and primary phases; version 6 had an error, used from version 7 on (`alnbzr_altizr/README.md`) |
| Al–Ti–Zr | J. Wang et al., Calphad 70 (2020) 101801, doi:10.1016/j.calphad.2020.101801; Z. Kahrobaee et al., Crystals 12 (2022) 1184, doi:10.3390/cryst12091184 | parameters of the first, three terms fitted to the tie-lines and DTA of the second; used from version 6 on (`alnbzr_altizr/README.md`) |

From the Al–Cr–Ti paper:

- The authors use one Al–Ti description (AlTi-08Wit) in Al–Cr–Ti, Al–Nb–Ti, Al–Ta–Ti, Al–B–Ti and Al–C–Ti, and say so. This is a reason, on binary evidence and model compatibility, to
  take their binaries for Al–Cr, Al–Nb, Al–Ta and Al–Ti together.
- **B2 is a large field in the ternary** (for example at 1473 K from about 15 to 40 at.% Al, Fig. 10c, calculated), although it is nearly absent in binary Al–Cr.
- **The Laves phase C14 dissolves up to about 40 at.% Al** (text and Fig. 10). RHEA9's Laves phases have no Al. Without it, alloys with Cr and Al cannot be right.
- The measured tie-lines between B2/A2 and C14 at 1073–1473 K (Fig. 10) can serve as ternary evidence.

## DFT cells (`dft/`): B2

Energy of B2 XAl relative to the bcc elements, kJ/mol of atoms (`dft/results.csv`):

| Zr | Ti | Hf | Nb | V | Ta | Mo | Cr | W |
|---|---|---|---|---|---|---|---|---|
| −37.2 | −35.7 | −32.9 | −7.4 | −3.2 | +3.5 | +5.1 | +13.8 | +28.6 |

- Al–Ti agrees with the assessed B2 (AlTi-08Wit: −38.2).
- For Al–Nb, Al–Cr and Al–Mo the assessed B2 is much more stable than the DFT value (−39.0, −17.4 and −25.3 kJ/mol in the 09Wit, 15Wit and 16Pen datasets).

### All 29 cells: the two-shell estimate of the disordered phase is not reliable enough

kJ/mol of atoms at x = 1/2, relative to the bcc elements (`dft/results.csv`, `dft/comparison.csv`):

| X | E_B2 | E_B32 | E_random (two-shell estimate) | bcc in the assessments | miss of the pair model for X3Al |
|---|---|---|---|---|---|
| Cr | +13.8 | −11.7 | −2.4 | −7.5 to −14.6 | +6.1 |
| Hf | −32.9 | −5.9 | −11.2 | −36.2 | −6.7 |
| Mo | +5.1 | −22.4 | −9.9 | −11.6 to −21.2 | +8.4 |
| Nb | −7.4 | −11.4 | −7.6 | −11.9 to −26.0 | −2.3 |
| Ta | +3.5 | −0.7 | +0.5 | +1.8 to −22.2 | −5.1 |
| Ti | −35.7 | −16.2 | −17.0 | −32.1 to −38.9 | −6.7 |
| V | −3.2 | −11.4 | −6.5 | −19.8 to −34.2 | −5.2 |
| W | +28.6 | −6.0 | +4.1 | −6.2, −6.7 | +8.8 |
| Zr | −37.2 | −9.4 | −14.0 | −20.2 to −41.3 | −6.4 |

- **Correction.** After the Al–Nb and Al–Ta cells alone, an earlier version of this file said that DFT confirms the weak Al–Ta interaction and favours the weaker Al–Nb assessments. That was
  premature: the estimate is less attractive than the assessments for nearly every element, also for Al–Ti (−17 against about −33), where the assessment rests on many measurements. The pair model
  misses the X3Al cells by up to 9 kJ/mol. It cannot judge Al–Ta or Al–Nb.
- The energies of the ordered cells themselves are direct results. B2 is far below B32 for Ti, Zr and Hf and far above it for Cr, Mo and W.

### Direct check with random cells (`dft/make_sqs8.py`, `dft/sqs.csv`)

Eight-atom SQS on ideal lattice positions; kJ/mol of atoms at x = 1/2. Relaxed cells are running and will lower the values somewhat.

| | SQS | two-shell estimate | assessments |
|---|---|---|---|
| Al–Ti (calibration) | −28.4 | −17.0 | −32.1 to −38.9 |
| Al–Nb | −19.1 | −7.6 | −23.6 to −26.0 (08Zhu, 09Wit, 23Fio, 98Sau); −14.5 (97Ser-LB); −11.9 (15He) |
| Al–Ta | −14.0 | +0.5 | −15.2 (90Kat); −22.2 (98Sau); −0.1 (10Wit); +1.8 (96Du-LB) |

- For Al–Ti the SQS is close to the assessments, so the method can be used for the other pairs.
- **Al–Nb: the stronger assessments are supported.**
- **Al–Ta: the nearly zero interaction of 10Wit and 96Du-LB is contradicted.** The original suspicion was right. 90Kat (−15.2) is closest.

### Random cells of Hf, Zr, V and Cr; Al–Ta again

- SQS energies: Zr −24.6, Hf −22.8, V −15.6, Cr +1.0 kJ/mol (assessments −20 to −41, −36, −20 to −34, −7 to −15). Unrelaxed, non-magnetic. They lie above the assessments by 5 to 14 kJ/mol;
  the order Zr, Ti, Hf < Nb, V, Ta is the same. This offset has to be kept in mind for Al–Ta (−14).

### Al–Ta: decision

Enthalpies of formation, kJ/mol of atoms (DFT: `dft/compounds.csv`, `dft/sqs.csv`; sigma read from the nearly converged calculation, remaining error below 0.1):

| | DFT | 10Wit | 98Sau | 90Kat | 96Du-LB |
|---|---|---|---|---|---|
| bcc, x = 1/2, disordered | −14.0 (unrelaxed) | **−0.1** | −22.2 | −15.2 | **+1.8** |
| sigma Ta2Al | −23.4 | −22.0 | −24.0 | **−40.1** | **−13.0** |
| Al3Ta | −30.5 | −29.9 | −32.6 | **−39.6** | −25.9 |

- 10Wit has the right compounds and rests on the newest measurements; only its bcc interaction is contradicted. 98Sau agrees with DFT everywhere, but its sigma phase has another sublattice model
  (8:4:18) and cannot be merged with that of Al–Nb. 90Kat and 96Du-LB are ruled out by the compounds.
- By rule 3 the bcc interaction of 10Wit is changed: **L0(BCC_A2,Al,Ta) = −60000 + 26 T** (was −579). H gives the DFT energy, S keeps the solubility at the temperatures of the sigma/liquid equilibria:
  sigma up to 2349 K (2346), 6.2 at.% Al in Ta at 2300 K (6.4). At 1673 K the solubility rises from 1.4 to 4.3 at.% (98Sau 5.5). `al_ta_change.txt` shows the alternatives.
- Al3Ti, Al3Nb and Al3Ta: DFT −39.4, −41.0, −30.5 (assessments used: −35.9, −42.7, −29.9).

## Ten-element build (`build_rhea10.py`), provisional

- Reads `database/RHEA9-SGTE.tdb` and only adds parameters (521 kept, 1471 added). `python build_rhea10.py ../../database/RHEA9-SGTE.tdb sgte_sources OUT.tdb` rebuilds `database/RHEA10-SGTE.tdb` from the files of this repository (the order of terms inside a sum may differ).
- During the tests the file was called `RHEA10-SGTE_trial.tdb` (version history).
- **Repaired for the release:** the magnetic terms TC and BMAGN of AlCr2 for (*:*) were lost when the trial file was written (1990 instead of 1992 parameters). Effect: at most 4.4 J/mol of atoms at 300 K, 0.3 at 600 K and 0.04 at 1000 K. The build script now stops if a parameter is lost. All tests were repeated with the released file on 25 December 2026: seven test sets, as-cast alloys, ternary phase sets, ordering temperatures, binaries, 300 alloys without Al. Every phase set and every score is the same as with version 11, and Al–Cr now agrees with its source (`check_binaries10.csv`).
- Provisional selection: AlCr-15Wit, AlHf-02Wan, AlMo-10Cup, AlNb-09Wit, AlTa-10Wit with a changed bcc interaction (see above), AlTi-08Wit, AlV-18Ber, AlW-17Wan, AlZr-20Lon.
- Isostructural compounds of different binaries are one phase (list in the file header). The only conflict was the pure-Al endmember of A15; the difference is moved into an interaction parameter.
- **Al–Nb–Ti** (`al_ternary_parameters.csv`): 39 parameters of bcc, liquid, hcp, A15, sigma and D0_19 from V.T. Witusiewicz et al., J. Alloys Compd. 472 (2009) 133–161, Appendix A. They were
  fitted by the authors to ternary measurements. Up to version 7 the terms of gamma TiAl, D0_22, TiAl2, Ti2Al5 with Nb were left out; version 8 has them (`alnbti/make_rows_gamma.py`; version 10 also has fitted B2 terms and a changed ternary bcc term, `b2_order/README.md`), and the ternary terms of bcc, hcp and liquid are
  adjusted to the Nb–Ti interaction of RHEA9 (the authors: bcc 8.9 against 13.0 kJ/mol, liquid 3.0 against 7.4; `alnbti/shift_nbti.py`). Annealed alloys: 9 -> 32 of 52 right (`b2_order/README.md`). Still left out: O1, O2 and Al3NbTi4 (low temperature).
- `check_alnbti.py`: four-phase points of the paper. L + A15 = bcc + sigma: phase compositions within 0.6 at.%; the points at 40-55 at.% Al suffer from the missing Nb in gamma, as expected.
- **B2** (`b2_parameters.csv`): Al–Ti, Al–Nb (with the Al–Nb–Ti terms) and Al–Cr from the same authors. Al–Hf and Al–Zr from DFT were tried and **rejected**: in Al–Zr the ordered phase replaces measured
  compounds (`check_b2.py`), because the bcc phase of the assessments already has the DFT energy of B2. V, Mo, Ta, W: B2 is not favoured in DFT, no parameter. So B2 can only be predicted for alloys in which Al–Ti, Al–Nb or Al–Cr order. **This was too narrow: see `test2/README.md` (B2 of the type Ti(Al,Mo)). Terms with Mo and Ta: `almoti_altati/`.**
- `check_binaries10.py` (216 points for each pair, 700-2300 K): same phases as the source datasets except one point of Al–Zr at a liquidus (3 J/mol); Gibbs energies within 58 J/mol
  (`check_binaries10.csv`).
- `check_without_al.py`: 130 random alloys without Al give exactly the RHEA9 results (900 to 2700 K; later 300 alloys, same range).
- Known weakness: Al in the Laves phases is an estimate (+60 kJ/mol of formula units) except Al2Hf and Al2Zr, so Al will hardly dissolve in Laves phases, although up to about 40 at.% is measured in C14 of Al–Cr–Ti.

## Al in the Laves phase Cr2Ta: DFT and rule (written before the first result)

Until version 4 the interaction Cr–Al on the small site of (Cr,Al)2Ta was the mean of the Nb, Ti and Zr cells (+56 kJ/mol), and C14 used the C15 energies. New cells: C15 Cr2Al2Ta2, Cr3AlTa2, CrAl3Ta2
(`dft/make_laves_al.py`) and C14 Cr2Ta, Al on 2a, Al on 6h, Al2Ta (`dft/make_laves_c14.py`).

1. C15: L0(Cr,Al:Ta) from the half-filled cell by the formula of the other metals. The two quarter cells only show whether one regular interaction is enough.
2. C14: Al2Ta from its own cell; L0(Cr,Al:Ta) is the mean of the values of the two mixed cells, each L = ΔE/(y(1−y)) against C14 Cr2Ta and Al2Ta. Entropy term of Al2Ta as in C15.
3. C36 keeps the C15 values. Cr2Ta itself stays as assessed.
4. The values are used as they come out if all nine Al binaries stay unchanged. If Al2Ta in C14 appears in binary Al–Ta, it is raised until it does not.
5. Then version 5 is frozen and committed. The new blind test (`test3/`) is calculated only after that.

**First results (C15), 2026-12-24:** L(Cr,Al:Ta) = −24 kJ/mol from the half-filled cell (−33 and −66 from the quarter and three-quarter cells), instead of the +56 kJ/mol estimated before. The sign agrees with
the abstract of Wang et al., J. Phase Equilib. Diffus. 42 (2021) 107, doi:10.1007/s11669-021-00862-4 (found after the C15 results): the hexagonal Cr2Ta phase has a large composition range at 1273 and 1473 K, and there is no
ternary compound. Their data are a check of version 5, no fit.

Added before any calculation with version 5: with a Ta cell in the list, the mean over all metals would also change (Cr,Al)2Hf. A metal without its own cell therefore gets the mean of its own group
(Ti, Zr for Hf; Nb for V–Al with Ta; Zr for V–Al with Ti and Hf).

**Change of the rule for C14 (before any calculation with version 5):** the assessment of X. Xia et al., J. Alloys Compd. 980 (2024) 173607, doi:10.1016/j.jallcom.2024.173607 (24Xia) became available. As for the other
ternaries, an assessment fitted to the measured phase diagram has precedence over DFT: C14 and the other phases of Al–Cr–Ta come from 24Xia by the rules of `almoti_altati/make_rows.py`; C15 and C36, for which
24Xia has no Al, keep the DFT value. The C14 cells are now only a comparison. Details: `alcrta/README.md`.

## Error of version 11 up to release 1.0.1: false Al2Ti without Al (found 2026-12-25, extended and repaired 2026-12-28)

**What happened.** RHEA10 formed a compound of the Al2Ti type that contained no Al, only Nb and Ti. In binary Nb–Ti it appeared below about 880 K and was up to 252 J/mol of atoms more stable than bcc + hcp.
The reason is the published endmember G(AL2TI,TI:NB) = +300 J/mol of the Al–Nb–Ti assessment, which was meant for alloys with much Al.

**With a little Al it stays** (an earlier version of this note said that it is gone at 2 % Al; that was wrong). Equilibria at 700, 750, 800 and 850 K of alloys with 25, 40 and 50 % of the metal as Nb, the rest Ti:

| at.% Al | states with false Al2Ti | largest amount |
|---|---|---|
| 0.5 | 12 of 12 | 74 % |
| 1 | 12 of 12 | 65 % |
| 2 | 8 of 12 | 45 % |
| 3 | 1 of 12 | 1 % |
| 5 | 0 of 12 | – |

It also appears with 1 or 2 % Al and 5 or 15 % Cr. With 5 or 15 % of Zr, Hf, Ta, V, Mo or W it does not.

**Other endmembers.** Fifteen endmembers without Al, in nine compounds of Al, lie 0 to 300 J/mol of atoms above the pure elements (AL3M_D022, AL5TI2, AL69TA39, ALM3_A15, SIGMA_D8B, TAU_L12, AL2TI, ALTI_L10, ALTI3_D019).
Ten of them are exactly zero in the source assessments. Only AL2TI became stable without Al, and only in Nb–Ti alloys. The survey (`check_low_al.py`):
all 36 pairs of metals with 1 % Al (three ratios, 750 and 1000 K, 216 states) and 175 random alloys of three to five metals with 0.5 to 5 % Al (700 to 1300 K). In these random alloys the poorest compound was AlMo4Zr9 with 7 % Al.
This is a sample; it does not rule out other cases.

**Not affected:** the test results. In the stored equilibria of version 11 no compound holds less than 7 % Al (AlMo4Zr9, which always has 1/14).

**In release 1.0.1 and before:** use RHEA9 for alloys without Al, and check the Al content of every Al compound in alloys rich in Nb and Ti with up to 3 % Al. The repair is below. The app and `calphad_screen.py`
test every equilibrium and report a compound with less than 5 % Al as a false phase (`false_al_phases`), in case another one exists.

## Repair of the false Al compounds (rules written on 2026-12-28, before the tests)

Approved by the author of the database. It corrects an error of the model and is not a fit: no measured alloy is used to choose a value. Known beforehand from a trial in memory: +5 kJ/mol of atoms removes the
false Al2Ti in 16 Nb–Ti states, and three test states keep their phases.

1. The endmembers without Al that lie 0 to 300 J/mol of atoms above the pure elements (15, list above) are raised by 5 kJ/mol of atoms, the same as the convention for pure Laves endmembers. No other value is tried unless rule 3 fails.
2. The nine Al binaries must stay as they are. An endmember that belongs to an assessed binary (Ti:Ti and Zr:Zr of Ti3Al) keeps its value if raising it changes that binary.
3. In `check_low_al.py` (Nb–Ti, all pairs, 175 random alloys) no compound may hold less than 5 % Al. If one does, its endmember is raised by 10 kJ/mol, the value of the other estimated compounds.
4. Without Al the phases must be those of RHEA9 from 600 to 2700 K.
5. All tests with Al are repeated once, and the scores are reported as they come out. If a score falls, the repair is not adopted without asking the author again.

**Result of rule 2:** raising Ti:Ti of Ti3Al changes Al–Ti (9 of 216 points), so it keeps its value. Raising Zr:Zr changes nothing in Al–Zr.

**Result of rule 5 for the 14 others: rejected.** The false Al2Ti is gone and all 118 states of alloys with four or more elements are unchanged, but the ternary systems fall from 151 to 147 of 248:
Al–Nb–Ti 30 → 28 (TiAl loses stability through its two Nb–Ti endmembers), Al–Cr–Nb 24 → 22 (A15 through its Cr–Nb endmember). These endmembers are part of the published descriptions of real phases and never caused a false one.

**Adopted: only G(AL2TI,TI:NB), +100 → +5100 J/mol of atoms.** It is the only endmember that caused the error. This choice was made after the result above, so it departs from rule 1; it was then tested with the full set:

| test | result |
|---|---|
| nine Al binaries (`check_binaries10.py`) | as before |
| `check_low_al.py`: 116 Nb–Ti states, 216 states of all pairs, 180 random alloys | no compound with less than 5 % Al (before: 38 of the 116) |
| without Al: 180 random alloys at 500–900 K, 180 at 900–2700 K, all 36 pairs at 500–900 K | exactly RHEA9 |
| heat-treated alloys with four or more elements (118 states), 63 cast states, 16 alloys of Kozlík without Al | all phases and amounts (0.5 %) as before: 79 of 108, B2 3 of 22 |
| nine ternary systems | every state as before: 151 of 248 |
| ordering temperatures (two sets) | as before |

The stored result files of version 11 are therefore also those of the repaired database and were not replaced.

## Better search for the equilibrium (2026-12-25)

While the app was extended to Al, a stronger search was written (`../../calphad_screen.py`, used by `test/robust.py`). The earlier routine never tested a phase that it already had, so it could miss an ordered state or a second composition of it,
and its refinement stopped too early. The new one tests every phase from six starting points, follows the gradient, and repeats until no phase has a driving force above 0.1 J/mol of atoms. Everything of version 11 was calculated again:

| | before | now |
|---|---|---|
| heat-treated alloys with four or more elements (118 states with duplicates), with and without the ternary terms | 79 and 64 of 108 | the same, no phase set and no energy changed |
| nine ternary systems, version 11 | 153 of 248 | **151**: Al-Nb-Zr 33 -> 31, Al-Nb-Ti 32 -> 30, Al-Ti-Zr 7 -> 9; 11 phase sets changed |
| nine ternary systems without the ternary terms | 57 | 57 |
| databases of the authors | Al-Ta-Ti 11 of 32, Al-Ti-Zr 7 of 18 | 14 and 8; the others are the same |
| RHEA9, 103 heat-treated states (`../../validation/annealed/check_minimum.py`) | | nothing more stable found |

Of the 929 calculations (three databases) all but three end with every phase at or below 0.1 J/mol of atoms: Al75V12.5Zr12.5 with and without the ternary terms (at exactly 75 % Al the chemical potentials are not unique) and one Al-Mo-Ti state without the ternary terms (1.6 J/mol).
**Not repeated:** the decisions of the earlier versions, the fits, and the first (blind) scores were made with the earlier routine and are reported as they were. Numbers such as 33 of 46 or 32 of 52 in the READMEs of the subfolders are from that time.
