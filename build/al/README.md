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

## DFT cells (`dft/`), interim: B2 only

Energy of B2 XAl relative to the bcc elements, kJ/mol of atoms (`dft/results.csv`):

| Zr | Ti | Hf | Nb | V | Ta | Mo | Cr | W |
|---|---|---|---|---|---|---|---|---|
| −37.2 | −35.7 | −32.9 | −7.4 | −3.2 | +3.5 | +5.1 | +13.8 | +28.6 |

- Al–Ti agrees with the assessed B2 (AlTi-08Wit: −38.2).
- For Al–Nb, Al–Cr and Al–Mo the assessed B2 is much more stable than the DFT value (−39.0, −17.4 and −25.3 kJ/mol in the 09Wit, 15Wit and 16Pen datasets).
- Whether B2 is favoured against the disordered solution, and whether the Al–Ta interaction is right, can only be said when the X3Al and B32 cells are done.

### Al–Ta and Al–Nb, all cells done

| | E_random at x = 1/2 (DFT, from B2 and B32) | assessments, bcc at x = 1/2 |
|---|---|---|
| Al–Ta | +0.5 kJ/mol | −0.1 (10Wit), +1.8 (96Du-LB), −15.2 (90Kat), −22.2 (98Sau) |
| Al–Nb | −7.6 kJ/mol | −11.9 (15He), −14.5 (97Ser-LB), −23.6 to −26.0 (23Fio, 08Zhu, 09Wit, 98Sau) |

- **The weak Al–Ta interaction is confirmed.** The suspicion stated above was wrong; AlTa-10Wit can stay as it is.
- For Al–Nb DFT favours the weaker assessments (15He, 97Ser-LB). B2 is not favoured against the disordered solution (−7.4 against −7.6 kJ/mol).
- The pair model misses the X3Al cells by −2.3 (Nb) and −5.1 kJ/mol (Ta), so its uncertainty is a few kJ/mol. It cannot decide between 15He and 97Ser-LB.
