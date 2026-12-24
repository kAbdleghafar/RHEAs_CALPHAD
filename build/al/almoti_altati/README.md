# Al–Mo–Ti and Al–Ta–Ti

Sources (parameters from the supplementary files, which are not stored here):

- **18Wit**: V.T. Witusiewicz et al., J. Alloys Compd. 749 (2018) 1071–1091, doi:10.1016/j.jallcom.2018.03.283
- **11Wit**: V.T. Witusiewicz et al., Intermetallics 19 (2011) 234–259, doi:10.1016/j.intermet.2010.10.002

`make_rows.py` writes the parameters into `../al_ternary_parameters.csv` and `../b2_parameters.csv`. Al–Ti is the same in all files. Al–Mo (09Du there, 10Cup here), Mo–Ti and bcc Al–Ta differ. Calculated
corrections keep the published ternary energies; **nothing is fitted**:

- Solution phases: for a binary a–b with D = L0 there − L0 here, 4·D is added to the ternary orders of a and b and D to that of the third element c. The energy is then exact at the equimolar composition and near
  pure c. (Al–Cr–Nb and Al–Cr–Ti have 3·D on all orders, exact only at the equimolar composition.)
- Compounds: 2·(difference of the endmembers) on L0 of the sublattice that mixes.
- Al3Mo in the two Al3Ti structures exists only in the ternary description. It is moved with the stable Al3Mo, otherwise it would appear in binary Al–Mo.
- hcp Al–Ta (metastable) is taken from 11Wit: −111000 + 36.6 T (was −579).
- New phases: AL6MOTI3 (3:1:6), ALTATI2_O (O phase), TI3TAAL2_B82. Combinations that no assessment describes get +10 kJ/mol of atoms, as in the other merged compounds.

**B2.** 18Wit describes ordering with Mo by L(Al,Mo,Ti:Ti) = −54700, +22510, +22510; binary Al–Mo gets no ordering energy. 11Wit uses a pair energy Al–Ta, −8656 + 1.5 T, with the same L(Al,Ta:X) for every X in the
system (Al, Ta, Ti). Here it is kept the same for the other metals too, so that it stays a pure pair energy. Open point: our DFT does not favour B2 AlTa (`../dft/results.csv`, +3.5 kJ/mol). The published value is used
because it was adjusted to measured ternary equilibria; bcc Al–Ta does not order in the binary phase diagram (`../check_b2.py`).

## Checks

**Against the authors' databases** (`compare_source.py`, `compare_mo.txt`, `compare_ta.txt`; 44 compositions, bcc without ordering; in brackets the 25 with Al ≤ 45 and Ti ≥ 25 at.%):

| T, K | Al–Mo–Ti same phases | phase amounts agree | Al–Ta–Ti same phases | phase amounts agree |
|---|---|---|---|---|
| 1173 | 33 (18) | 91 % (91 %) | 38 (21) | 96 % (97 %) |
| 1373 | 33 (19) | 91 % (91 %) | 40 (22) | 93 % (93 %) |
| 1573 | 28 (18) | 86 % (94 %) | 42 (25) | 97 % (98 %) |
| 1773 | 32 (23) | 83 % (97 %) | 37 (23) | 96 % (98 %) |

Al–Mo–Ti agrees less because the authors use other Al–Mo and Mo–Ti binaries; ours are not changed for this.

**Against the measured annealed alloys of the two papers** (`measured_alloys.csv`, `check_measured.py`, `measured_*.txt`; whole phase set):

| | authors' database | RHEA10 version 3 (no ternary term) | version 4 |
|---|---|---|---|
| Al–Mo–Ti, 21 states | 9 | 5 | 7 |
| Al–Ta–Ti, 32 states | 11 | 0 | 12 |

(Version 3 was solved with one sampling only, not with `robust.py`.) The low numbers of all databases have a common cause: many alloys with 44–50 at.% Al are listed with gamma TiAl, which the authors' own
calculation does not give at the annealing temperature either; it probably formed during cooling (about 3 K/s).

Weights 3, 3 and 1 instead of 4, 4 and 1 for Ti as the third element (exact at 50 at.% Ti) were tried: the same total on the measured alloys (9 + 10 against 7 + 12), but less agreement with the authors at 1573 K. 4, 4, 1 stays.

**Unchanged:** nine Al binaries (Al–Zr one point at 3 J/mol, as before), B2 in the binaries, 100 random alloys without Al (difference 0), Al–Nb–Ti, Al–Cr–Nb (24 of 26), Al–Cr–Ti (40, 40, 39 and 41 of 44).

Diagnosis after the tests (nothing adopted): without the bcc term of Al–Ta–Ti only 6 of the 32 measured Al–Ta–Ti states are right instead of 12 (`measured_ta_no_bcc_term.txt`), so the term stays.
