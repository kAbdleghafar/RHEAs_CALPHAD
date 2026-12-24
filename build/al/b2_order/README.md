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

# Data (`ordering_ternary.csv`, 31 rows)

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

Notes
- The Nb-rich values are indirect: size of the ordered domains after quenching from different temperatures. They are ranges of 80-100 K.
- Contradictions between sources: (a) 18Wit no. 17 (1674 K) against TAM9 and TAM10 of Dis22 (1560, 1558 K) with nearly the same composition; (b) 11Wit no. 24 (Ti-38Al-12Ta, 1793 K) against Das03 (Ti-33Al-17Ta,
  1478 K). (c) About 1670 K was assumed for Ti-25Al-25Nb in older work (no domains after slow cooling from 1673 K); two DTA studies give 1414 and 1442 K. 09Wit fitted to the older statement (Dis22, section 4.3.1.1).
- Not evaluated: Kainuma et al., Intermetallics 8 (2000) 869 (boundary in Al-Cr-Ti at 1273 K; abstract: extrapolated to about 23.5 % Al in Al-Ti; version 7 gives 1445 K there), Vasudevan et al., Scr. Mater. 35 (1996) 1033,
  and neutron data for Ti-44Al-3Mo and -7Mo (bcc composition not known). No measured ordering temperature was found for Al with V, W, Hf or Zr without Ti.
- No ordering was seen in Ti-(40-41)Al-(1.5-1.8)W (Dis22).

# Result for version 7 (`v7.csv`, `v7.txt`)

Difference = calculated - measured, K (to the nearest limit for ranges).

| Al content | Al-Nb-Ti | Al-Mo-Ti | Al-Ta-Ti |
|---|---|---|---|
| 30-40 % | **+154** (11) | **+127** (4) | +122 (2; +245 and -2) |
| 22-26 % | +46 (4) | -22 (3) | -32 (3) |
| 11-18 %, Nb-rich | **-159** (3) | no data | no data |

**The B2 order of version 7 is not too weak in general. Its dependence on the Al content is too steep: too strong above 30 % Al, right at about 25 %, too weak below about 18 %.** Between Nb-15Al-10Ti (11 % Al)
and the maximum near 33 % Al the measured temperature rises by about 300 K, the calculated one by about 700 K. The superalloys have 5-20 % Al,
so they lie on the weak side: a likely reason for the missing B2 there, found without any use of the test alloys.

- The models of 08Wit, 09Wit and 11Wit were made for TiAl alloys with 35-50 % Al. The Al-poor side is an extrapolation.
- A higher B2 energy for every pair would be the wrong correction: it would make the Al-rich side worse. What is missing is a term that acts on the Al-poor side (order between a sublattice of Nb/Ti and one with a
  little Al), `L(Al,X:X)` and `L(Al,X:Y)`.
- In Al-Nb the Al-poor side of the B2 model is a pure assumption (a regular pair energy), and A15 replaces ordered bcc in the binary, so there is room to change it without changing the binary diagram.
- Limits of the evidence: at low Al there are only three alloys, all Nb-rich and measured indirectly. For Mo and Ta there is nothing below 22 % Al. DFT cells with little Al can fill this gap.

Rule 4 is met for Al-Nb-Ti (clear error, with opposite signs at low and high Al, so a mean over the whole system would hide it). Nothing has been changed in the database yet.

    python compare.py DB.tdb [OUT.csv]
    python trend.py DB.tdb
