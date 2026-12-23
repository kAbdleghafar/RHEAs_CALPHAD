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
