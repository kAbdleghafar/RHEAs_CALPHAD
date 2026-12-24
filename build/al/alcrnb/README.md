# Al–Cr–Nb

Source: C. He, F. Stein, *Thermodynamic assessment of the Cr–Al–Nb system*, Int. J. Mat. Res. 101 (2010) 1369, doi:10.3139/146.110420 (Table 1: parameters; Figs. 1–3: measured sections at 1723, 1573 and 1423 K).

Of its three binaries, Al–Nb (09Wit) and Cr–Nb (93Cos) are the ones of RHEA10. Only Al–Cr differs: Liang et al. 2008 there, Witusiewicz et al. 2015 here.

## Rule (written before the fit)

1. The published parameters are first checked in a database with their own binaries (`check_alcrnb.py he`). It has to give the measured phases and the enthalpies of Table 2 of the paper.
2. All published ternary parameters are taken as they are, except the ternary interaction of bcc, which has to make up for the different Al–Cr. If this is not enough, the interaction of Al and Cr in C14 and C15 is
   next. The number of changed parameters is kept as small as possible.
3. The fit uses only the 26 alloys and the tie-lines of Al–Cr–Nb (`alloys.csv`, `tielines.csv`). No alloy with four or more elements is calculated before the fit is finished.
4. The binaries Al–Cr, Al–Nb and Cr–Nb have to stay unchanged.

## Result

| Database | Phases right (26 alloys) | Mean of the largest composition difference, at.%: bcc / Laves / sigma / NbAl3 |
|---|---|---|
| the paper's own (`result_paper.txt`) | 25 | 2.3 / 1.2 / 2.2 / 2.5 |
| RHEA10 without Al–Cr–Nb | 9 | 22.7 / 7.1 / 5.2 / 1.2 |
| RHEA10 + published ternary parameters, unchanged | 22 | 7.8 / 1.7 / 2.4 / 1.6 |
| **RHEA10 + correction for Al–Cr, adopted** (`result_rhea10.txt`) | **24** | **5.5 / 1.6 / 2.2 / 1.6** |

- **No parameter was fitted in the end.** The correction is calculated: 3·(L0(Al,Cr) of Liang − L0 of Witusiewicz) on every ternary order of bcc and on the one of the liquid. The energy at equal parts of Al, Cr and Nb is then
  the one of the paper (difference 0 J/mol at 1423, 1573 and 1723 K).
- A first version put the bcc correction on order 0 only, which restores a third of it. It gave 25 alloys but larger composition differences (bcc 6.4). It was dropped because it does not do what the rule says.
- The two misses are at a phase boundary: 1723-3 (bcc not predicted; the paper's own database misses it too) and 1423-1 (3 % A15 too much).
- What is left is the Al content of Cr-rich bcc, about 5 at.% too high. It comes from binary Al–Cr and no ternary parameter removes it.
- Copy check: the compositions quoted in the text (40 and 37 at.% Al in Cr at 1573 and 1423 K) are found (40.6 and 37.1). The calculated enthalpies of C14 at 298 K differ from Table 2 by 0.6–1.9 kJ/mol; reason not known.
- NbAl3: Al3Cr of Witusiewicz et al. 2015 replaces that of the paper; L0(Al:Cr,Nb) is changed so that the energy at 20 % Cr on the Nb sites stays.
- Al on the small Laves site with V: L0(Al,V:Nb) and L0(Al,V:Ti) are adjusted so that the half-filled cell keeps its DFT energy with the new Al2Nb and Al2Ti.
