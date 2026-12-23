# Test of the ten-element database on measured alloys

Rules written before any calculation with RHEA10 on these alloys. No parameter is fitted to them, and the choice of the binaries (Al–Ta) is made before the first run.

## A. Al–Ti–Nb–Zr–Ta at 1673 K (Kozlík et al. 2026), the main test

J. Kozlík et al., J. Mater. Sci. (2026), doi:10.1007/s10853-026-13083-2, arXiv:2604.09204, CC BY 4.0. 42 alloys annealed for 168 h: 19 quinary (S1), 7 Al–Nb–Zr–Ta (S2) and 16 Ti–Nb–Zr–Ta (S3, no
Al, so also a new test of RHEA9). `kozlik2026_measured.csv` holds the measured phases and compositions, `kozlik2026_tchea.csv` the predictions with the commercial databases TCHEA4 and TCHEA8 that the
authors list. Both are extracted from supplementary material A by `extract_kozlik.py`; changes: layout only.

- Calculation: overall composition measured by EDS (rows "valid"), 1673 K, all phases, B2_BCC in place of BCC_A2.
- **bcc and B2 count as one phase** ("bcc"). The authors attribute the fine bcc/B2 mixtures to decomposition; they do not separate them by EDS.
- Scored for each alloy: (1) single-phase bcc or not; (2) sigma present or not; (3) an Al–Zr-rich compound present or not (measured: Al3Zr5 type; calculated: any compound with Al and Zr as main elements,
  including C14 Al2Zr); a calculated phase counts from 1 mol% on.
- For phases found in both: mean absolute difference of the phase compositions (EDS rows P0, P1, ...).
- The same scoring is applied to TCHEA4 and TCHEA8 without O and N, because RHEA10 has no O and N. The authors find that O and N help to form the Al–Zr compound; this limits part (3) for every database.

## B. AlNbTiZr at 1473 K

5 h at 1473 K: B2 and a Zr5Al3-type phase; as cast only B2 (doi:10.1080/02670836.2018.1446267, abstract).

## C. Al alloys of Borg et al. (2020)

44 alloys, 59 entries. As-cast: single bcc if the bcc window below the solidus is at least 100 K wide, as for RHEA9. Heat-treated: at the annealing temperature where a source gives it (AlNbTiV–Cr and AlNbTiV–Zr
series: 1473 K, 24 h); entries without a known temperature are not scored. An alloy that is only B2 counts as single-phase; B2 is scored on its own.
