# Aluminium as a tenth element (in work)

**Goal.** An extension of RHEA9 for alloys with up to about 25 at.% Al. The result will be a separate file. RHEA9 stays as it is: without Al both must give the same phases.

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
| Al–Cr–Ti | V.T. Witusiewicz et al., J. Alloys Compd. 644 (2015) 939, doi:10.1016/j.jallcom.2015.04.231 | paper read; the parameters are only in its supplementary file, not yet available |
| Al–Nb–Ti | V.T. Witusiewicz et al., J. Alloys Compd. 472 (2009) 133 (part IV of the series Al–B–Nb–Ti) | not yet available |
| Al–Ta–Ti | V.T. Witusiewicz et al., Intermetallics 19 (2011) 234 | not yet available |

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

## First ten-element build (`build_rhea10.py`), provisional

- Reads `database/RHEA9-SGTE.tdb` and only adds parameters (521 kept, 322 added; 51 phases, B2 not yet included). No database file is released yet: the selection of the binaries is
  provisional until the random cells of all nine pairs are done.
- Provisional selection: AlCr-15Wit, AlHf-02Wan, AlMo-10Cup, AlNb-09Wit, AlTa-90Kat, AlTi-08Wit, AlV-18Ber, AlW-17Wan, AlZr-20Lon. `AlTa-90Kat` is unpublished work, distributed in the collection.
- Isostructural compounds of different binaries are one phase (list in the file header). The only conflict was the pure-Al endmember of A15; the difference is moved into an interaction parameter.
- `check_binaries10.py` (216 points for each pair, 700-2300 K): same phases as the source datasets except one point of Al–Zr at a liquidus (3 J/mol); Gibbs energies within 58 J/mol
  (`check_binaries10.csv`).
- `check_without_al.py`: 50 random alloys without Al give exactly the RHEA9 results.
- Known weakness: Al in the Laves phases is an estimate (+60 kJ/mol of formula units) except Al2Hf and Al2Zr, so Al will hardly dissolve in Laves phases, although up to about 40 at.% is measured in C14 of Al–Cr–Ti.
