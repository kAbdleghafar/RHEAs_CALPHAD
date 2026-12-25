# Al-V-Zr and Al-Mo-Zr: Laves phases (version 11)

Reason: the blind test of version 10 (`../test4/README.md`). The Laves phase of alloys with Al, Zr and V or Mo is 1 to 5 kJ/mol short of stable. In version 10, C14 has one term for Al and V next to Zr (-28747 J, from a DFT cell) and no Mo at all.

## Rules (written before the search for diagrams and before the first calculation)

1. **Order of sources:** a published thermodynamic assessment with parameters; if there is none, a fit to measured ternary phase diagrams and tie-lines; DFT formation energies only as a start value or as a check.
2. **What may change:** C14 and C15 terms with Al, Zr and V, and with Al, Zr and Mo, including Mo as a new constituent of C14. Other ternary phases only if the measured diagram has them and a source gives their composition. A ternary term
   of bcc only from a published assessment or if the measured bcc compositions need it. Binary terms stay. As few parameters as possible: one per system first, a second one only if the first leaves measured alloys wrong.
3. **Data for the fit:** only ternary alloys of Al-V-Zr and Al-Mo-Zr. No alloy with four or more elements is used. The alloys of `../test4` led to this work and their answers are known: they are calculated after the freeze and are no longer blind.
4. **Conditions for each system on its own:**
   - more measured phase sets right than in version 10 and the Laves phase in at least three quarters of the ternary alloys in which it was measured;
   - no Laves phase in ternary alloys in which none was measured, in more than one case more than version 10;
   - binaries unchanged (Al-V, V-Zr, Al-Mo, Mo-Zr, Al-Zr), alloys without Al unchanged, the ternary systems without the pairs Al-V-Zr and Al-Mo-Zr cannot change.
   A system that fails keeps its version 10 terms.
5. Mo in C14 needs endmembers with every other element of the phase. Those without data get the usual positive value (+5 kJ/mol of atoms or more), checked so that C14 with Mo does not appear in any system without Al and Zr.
6. Then the version is committed (frozen). Only after that: the old tests and `../test4` (not blind), and a **new blind test** (`../test5`) with the rules of `../test4` and three papers supplied by the user, which are not opened before the freeze:
   doi:10.3390/met11030514, doi:10.3390/met12060932, doi:10.1016/j.mtla.2020.100858 (only their abstracts are known).

# Al-V-Zr

## Sources

| Source | Use |
|---|---|
| Giesselmann et al. 2025, doi:10.1002/chem.202404248 (open), Tables 1, 2 and 4: 16 annealed ternary alloys (1123-1423 K, 4-12 days, furnace cooled), X-ray phases, Al content of C14 from the site occupancies | **fit**, `alvzr_alloys.csv` |
| Barros 2018 and 2023 (theses, University of Sao Paulo, 1200 C section and liquidus) and Calphad 84 (2024) 102663; Zhu et al. 2018, doi:10.1007/s11661-018-4532-4 (800 C section) | not reachable for now; used as a check if they become available |

No published thermodynamic assessment of Al-V-Zr was found.

## Scoring (written before the first calculation)

- `line` alloys (Zr one third): right if the measured Laves type is the main phase with at least 90 %. The alloys were X-ray pure or had below 3 % of other phases, and weighing errors of 1-2 at.% Zr give a few per cent of a second phase.
- `side` alloys: right if the set of phases above 2 % is the measured one. The Ti2Ni type phase is an oxygen phase (Zr3V3O) according to the source and is left out; so Zr2VAl and Zr2V2Al are read with care.
- x = Al/(Al+V) of C14 is compared where C14 is calculated. The spread of the source (refined against weighed) is up to 0.13.
- The as-cast alloy Zr2VAl2 and binary ZrAl2 are not used.

## Fit

- Version 10: 6 of 16 right (`v10_alvzr.txt`). C14 is right at the Al-rich end and splits into Zr-Al compounds and bcc between x = 0.25 and 0.67.
- One term, L0(Al,V:Zr) of C14: from about -49 kJ on 14 of 16. The alloy with x = 0.125 (measured C15) then becomes C14, so a second term is needed (rule 2): that of C15. The same change in both phases is wrong (C15 up to x = 0.5, 8 of 16).
- The change from C15 to C14 between x = 0.125 and 0.25 puts the C15 term 9 to 22 kJ above the C14 term. Used: 13 kJ (change at x = 0.19).
- With this link every C14 value from **-48 to -80 kJ** gives 15 of 16 (`scan_v.csv`). The miss is Zr2VAl, in which 38 % is the Ti2Ni type phase that is left out.

**Selection inside this range, written before the DFT cells were calculated:** the alloys do not decide, and the alloys of `../test4` must not. L0 of C14 = mean of the two DFT values of the C14 cells with Al on 2a (Al2V6Zr4) and on 6h (Al6V2Zr4), evaluated as for Al-Cr-Ta
(`../dft/laves_al_eval.py`: against C14 V2Zr and C14 Al2Zr). If the mean is outside -48 to -80 kJ, the nearest end of the range is taken. The C15 term is 13 kJ above.

The same cells with Mo (Mo8Zr4, Al2Mo6Zr4, Al6Mo2Zr4) are calculated as start values for Al-Mo-Zr.

# Al-Mo-Zr

Source found: X. Chen, J. Sun, C. Guo, Z. Du, *Experimental determination and thermodynamic modeling of the Al-Mo-Zr system*, J. Alloys Compd. 1076 (2026) 189395, doi:10.1016/j.jallcom.2026.189395 (preprint doi:10.2139/ssrn.6631511). It has isothermal sections at 1373 and 1473 K,
the liquidus projection and a set of parameters, so it is the first choice of rule 1. Not reachable from here; asked for.

From the abstract: up to 26.6 at.% Mo in Al2Zr (C14) at 1373 K and 30.5 at.% at 1473 K; ternary compounds Al6MoZr and AlMo4Zr9.

The paper and its supplement (the authors' database file) were supplied by the user. Neither is stored here; the 30 annealed alloys of Tables 2 and 3 are in `almozr_tielines.csv`. a11 and b8 do not fit their own phases by more than 5 at.% (in a11 the Mo and Zr contents look exchanged) and are
calculated at the mean of the measured phase compositions.

- Check of the source: the authors' file gives **22 of 30** phase sets here (`chen_own_database.txt`). It writes some compound energies as `L(...)`, which pycalphad ignores without a message; AlMo4Zr9 then never appears (16 of 30). They were read as `G(...)`. No database of this repository has such entries.
- **Version 10: 5 of 30** (`v10_almozr.txt`). C14 has no Mo; C15 takes its place up to 50 at.% Al.

## Transfer rule (written before the first calculation with it; no fit)

Rule 1 says that a published assessment comes first; it is taken as a whole, with the Mo solubility of the Zr-Al compounds. The binaries of the paper differ from those of RHEA10 (Al-Zr compounds 5 to 8 kJ/mol of atoms more stable in the paper, Al-Mo 3 to 6, Mo2Zr 2). So:

1. (Al,Mo)Zr phases (C14, AlZr, Al3Zr5, Al2Zr3, Al3Zr2, Al3Zr): the published interactions are unchanged and the Mo endmember is moved by the difference of the Al endmember, so the whole line moves by the same amount as its binary compound.
2. Al6MoZr (Al3Ti type) is the phase AL3M_D022 with Mo and Zr. Interaction = published + 4 (mean difference of its neighbours Al3Zr and Al3Mo - mean difference of its two endmembers).
3. AlMo4Zr9: new phase; the energy is moved by the mean difference of the three phases around it (Al3Zr5, bcc Zr with 10 % Al, Mo2Zr, weighted by the lever rule).
4. C15: Al dissolves little, so the published slope at Mo2Zr is kept: L = published + difference of Al2Zr(C15) - difference of Mo2Zr, both paper - RHEA10.
5. Terms of bcc and liquid: first without; added if the compositions of bcc need them (rule 2 above).
6. If a refit is still needed after that: one parameter at a time, the C14 interaction first.

## Result

| Database | Phase sets right (30) | C14 found where measured (15) | C14 where not measured |
|---|---|---|---|
| the paper's own | 22 | 15 | a6, a7, b7 |
| version 10 | 5 | 4 | a6, a7, b7 |
| transferred, no fit | 9 | 12 | a6, a15 |
| **transferred, four constants refitted** (`v11_almozr.txt`) | **17** | **15** | a6, a7, b7 |

- Refit (`scan_m.py`; rule 6): the C14 interaction keeps its published value, a change of it did not help. Changed are the constants of C15 (+70 kJ per formula: it took up to 38 at.% Al, measured 4 to 5), AlMo4Zr9 (+30, 2 kJ/mol of atoms), AlZr with Mo (-12) and Al6MoZr (+8).
  The order was C15 first and not C14, against rule 6, because C15 was the phase that was wrong.
- Left: at the Mo-rich side bcc with 5 at.% Al in place of A15 (a2, b2); AlMo4Zr9 in place of C15 at 1373 K (a1); compounds of binary Al-Zr (a10, a14, a15, b15). The terms of bcc and liquid of the paper are not used.

# Al-V-Zr: DFT cells and the value used

| C14 cell (12 atoms) | Energy of formation, kJ/mol of atoms |
|---|---|
| V2Zr | 2.7 |
| Al2V6Zr4, Al on 2a | -11.4 |
| Al6V2Zr4, Al on 6h | -36.8 |
| Al2Zr | -51.9 |

L0 from the two mixed cells (`eval_dft.py`): -4.6 and +23.7, mean **+9.5 kJ per formula**. This is outside the range -48 to -80 kJ that reproduces the measured alloys, so the selection rule gives its nearest end:
**C14 -48 kJ, C15 -35 kJ** (both -28.7 up to version 10).

DFT does not support this value, it has the other sign. The term is a fit to 16 measured alloys, not a DFT value. It also takes up what is wrong elsewhere: V2Zr is above the elements in DFT at 0 K, Al2Zr of the database is about
6 kJ/mol of atoms less stable than in the Al-Mo-Zr paper, and the alloys contain oxygen. Its use far from the Al-V-Zr side is therefore less safe than that of the Al-Mo-Zr terms.

Result (`v11_alvzr.txt`): **15 of 16** alloys, version 10: 6. Left: Zr2VAl, whose measured phase probably contains oxygen.

# Version 11: checks before the freeze (rule 4)

- Only new parameters with Al, Mo and Zr, and the two Al-V-Zr terms, differ from version 10 (1948 -> 1990 parameters in the file, 59 -> 60 phases).
- Laves phase where it was measured: C14 15 of 15 (Al-Mo-Zr) and 14 of 14 (Al-V-Zr), C15 3 of 4 and 1 of 1 (rule: at least three quarters). Where none was measured: 3 alloys, version 10 also 3.
- Without Al: 300 random alloys and 54 alloys with Mo and Zr next to the Laves composition: identical to RHEA9.
- Al-Mo, Al-Zr, Al-V as before; Al-Cr-Nb 24 of 26, Al-Nb-Zr 33 of 46, Al-Ti-Zr 7 of 18, all as before.
