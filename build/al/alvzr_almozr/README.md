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
