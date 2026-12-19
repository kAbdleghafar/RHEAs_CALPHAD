# Cr–Ti: choice of assessment (TASKS item 5)

**Result: RHEA9's Cr–Ti now comes from Flores et al. 2024, harmonised to the RHEA9 Laves
convention. It replaces Saunders 1998.** Saunders 1998 has no C36 phase, and its Cr₂Ti formation
enthalpy (−0.6 kJ/mol-atom) disagrees with PBE (−11.0) and with the six other assessments
(−6.8 to −11.4). The binary phase fields barely change. The annealed and as-cast benchmarks give
the same scores.

![Cr-Ti assessments](fig_crti_check.png)

## Assessments compared

All eight Cr–Ti datasets of the SGTE collection (Hallstedt 2025), surveyed with pycalphad
(`survey_crti.py`):

| key | assessment | Laves model |
|---|---|---|
| 98Sau | N. Saunders, COST 507 (1998) (LB) — **old RHEA9** | C14, C15; no C36 |
| 99Lee | J.Y. Lee et al., J. Alloys Compd. 291 (1999) 229 | C14, C15, C36; pure endmembers +54 kJ |
| 00Zhu | W. Zhuang et al., Z. Metallkd. 91 (2000) 121 | 3-sublattice C14/C36 |
| 02Gho | G. Ghosh, J. Phase Equilib. 23 (2002) 310 | C14, C15, C36; RHEA9 convention (+15 kJ) |
| 10Pav, 10Pav3SL | J. Pavlů et al. (2010), 2SL and 3SL | C14, C15, C36 |
| 22Sun | H. Sun et al., Calphad 79 (2022) 102505 | C14, C15, C36 (Hallstedt: "probably not such a good idea") |
| 24Flo | A. Flores, S. Chatain, P. Fossati, F. Stein, J.-M. Joubert, J. Phase Equilib. Diffus. 45 (2024) 417 | C14, C15, C36; DFT-based pure endmembers (+70 to +86 kJ) |

## Experimental reference

- **TiCr₂ polytypes** (Massalski, *Binary Alloy Phase Diagrams*, as tabulated by J. Aufrecht,
  PhD thesis, Univ. Stuttgart / MPI Metallforschung 2010, Table 1.1):
  - C15 is stable up to 800–1220 °C (1073–1493 K); the table gives a range because the
    transition depends on composition;
  - C36 is stable up to 1270 °C (1543 K);
  - C14 is stable up to 1370 °C (1643 K), where TiCr₂ goes over to bcc.
- **Flores 2024:**
  - New measurements: DTA of the three polytypes, Knudsen-cell mass spectrometry of the bcc
    activity, tie-lines from diffusion couples and equilibrated alloys, and DFT Laves enthalpies.
  - From the abstract: "the difference of the transformation temperature between C15 and C36 on
    both sides is much smaller than reported previously". This is the point where Flores 2024
    differs from the older diagram.
  - The full text was not reachable from here (the repository copy returned 403), so only the
    abstract is used.
- **Liquid/bcc minimum:** about 1400 °C (1673 K) near 50 at.% Cr (Cuff, Grant and Floe 1952, as
  reprinted). No eutectoid value was checked against a source read here.

## Results (`summary.csv`; temperatures in K, compositions as x_Cr)

| assessment | liquid/bcc min (x) | Laves T_max | C36 at x = 2/3 | C15→C36 Ti side | C15→C36 Cr side | eutectoid (x) | 1273 K tie-line, Ti side (bcc / Laves) | 1273 K tie-line, Cr side (bcc / Laves) | ΔH_f C15 Cr₂Ti, kJ/mol-atom | bcc G_ex, x = 0.5, 1273 K |
|---|---|---|---|---|---|---|---|---|---|---|
| experiment | ≈1673 (≈0.5) | 1643 | up to 1543 | 1073–1493 (either side) | | | | | PBE −10.96 | |
| **98Sau (old RHEA9)** | 1680 (0.38) | 1645 | **none** (C14 from 1100) | – | – | 970 (0.11) | 0.259 / 0.635 | 0.945 / 0.662 | **−0.59** | **4.77** |
| 99Lee | 1750 (0.37) | 1635 | 1041–1543 | 1489 | 1041 | 935 (0.13) | 0.283 / 0.636 | 0.920 / 0.664 | −6.83 | 2.38 |
| 00Zhu | 1710 (0.36) | 1630 | 1083–1543 | 1495 | 1083 | 945 (0.11) | 0.245 / 0.624 | 0.950 / 0.664 | −6.76 | 2.96 |
| 02Gho | 1690 (0.36) | 1640 | 1073–1545 | 1493 | 1073 | 945 (0.12) | 0.259 / 0.623 | 0.915 / 0.665 | −9.85 | 2.35 |
| 10Pav | 1710 (0.36) | 1635 | 1077–1557 | 1497 | 1077 | 975 (0.09) | 0.218 / 0.607 | 0.957 / 0.664 | −10.30 | 2.96 |
| 22Sun | 1710 (0.40) | 1620 | 1083–1551 | 1489 | 1083 | 975 (0.09) | 0.217 / 0.619 | 0.960 / 0.665 | −11.44 | 2.94 |
| 24Flo | 1685 (0.37) | 1645 | 1449–1545 | 1417 | 1449 | 945 (0.11) | 0.275 / 0.638 | 0.941 / 0.670 | −10.24 | 1.65 |
| **24Flo harmonised (RHEA9 now)** | 1685 (0.37) | 1635 | 1417–1555 | 1409 | 1417 | 945 (0.11) | 0.277 / 0.636 | 0.940 / 0.667 | −10.24 | 1.65 |

In plain words:
- **Phase fields.** The bcc/Laves fields, the Laves maximum (1620–1645 K vs 1643 K) and the
  liquid/bcc minimum (1680–1750 K) are nearly the same in every assessment. Saunders 1998 is not
  worse here.
- **Polytypes.** Saunders 1998 has C14 from 1100 K up and no C36. All the others have C36. The
  pre-2024 ones put C15→C36 at about 1075 K on the Cr side and 1490 K on the Ti side, as in the
  older diagram. Flores 2024 puts it at 1417–1449 K on both sides, from their new DTA.
- **Energetics.** Saunders 1998 gets the same phase diagram from a nearly zero Cr₂Ti enthalpy
  (−0.6 kJ/mol-atom, the rest from a −6.3·T entropy term) and a bcc that is twice as repulsive
  (G_ex +4.8 vs +1.6 to +3.0). The phase diagram only fixes the difference between them. In a
  multicomponent alloy, though, the Cr–Ti bcc term and the Cr:Ti Laves endmember are combined
  with other binaries, so the split matters. PBE (`../laves_v/dft/`, C15 Cr₂Ti −10.96) agrees
  with Ghosh, Pavlů, Sun and Flores (−9.8 to −11.4) and not with Saunders. Flores is also the
  only assessment fitted to measured bcc activities.

## Harmonisation of Flores 2024

Flores 2024 uses its own pure Laves endmembers (+70 to +86 kJ per formula unit instead of +15).
It is brought onto the RHEA9 convention as Cr–Hf was. The steps are in `../harmonise_laves.py`,
and the result is `../harmonised/CrTi-24Flo-LBconv.tdb`:
- G(i:i) = 3·GHSER_i + 15000.
- G(CR:TI) is kept as assessed.
- G(TI:CR) follows the zero-reciprocal rule.
- The four antisite interactions are removed. L(CR,TI:TI;0) and L(CR:CR,TI;0) are refitted to
  the source Gibbs energy over x(Ti) = 0.28–0.40, 800–2200 K:

| phase | L(CR,TI:TI;0) | L(CR:CR,TI;0) | G match: rms / max, J/mol |
|---|---|---|---|
| C14 | 41417 | 39007 | 80 / 388 |
| C15 | 42991 | 36900 | 82 / 439 |
| C36 | 43405 | 40860 | 77 / 386 |

The harmonised binary reproduces the source closely (last two rows of the table above):
- polytype transitions within 32 K;
- Laves T_max 10 K lower;
- tie-lines within 0.004;
- the liquid/bcc minimum and the eutectoid are unchanged.

## Effect on RHEA9 (`variants/`)

Two variants were built with `build_variant.py` and checked:
- **02Gho**: plugs in directly, since it is already on the RHEA9 convention.
- **24Flo, harmonised**: now the release.

| check | old RHEA9 (98Sau) | 02Gho | 24Flo harmonised |
|---|---|---|---|
| 36 binaries vs sources (`check_variant_binaries.py`) | 0 mismatches | 0 mismatches | 0 mismatches |
| annealed benchmark, class accuracy (26 scored) | 0.92 | 0.88 | 0.92 |
| annealed: second-phase type matched | 9/16 | 8/16 | 9/16 |
| as-cast Cr+Ti alloys (4): feasibility class | 4/4 as before | unchanged | unchanged |

- **02Gho** loses CrNbTiW at 1673 K. Its Laves solvus falls 10 K below the anneal, so it
  predicts single bcc for an alloy observed bcc + second phase. This is a borderline case.
- **24Flo harmonised:**
  - CrNbTiW: solvus 1678 K, with a second bcc instead of 2% C15.
  - CrMoNbTi (observed single bcc): solvus 1636 → 1580 K, so its margin below the anneal grows.
  - Laves fractions in the Cr+Ti alloys change by −7 to +5 points, e.g. CrMoTaTi 10.6 → 3.5%
    (still bcc + Laves as observed) and CrMoNbTiW 18.1 → 22.9%.
  - Solidus temperatures of the as-cast Cr+Ti alloys drop by 19–50 K.

Flores 2024 was adopted. It has C36. Its Laves enthalpy agrees with DFT, and its bcc is fitted to
measured activities. It is the only assessment that includes the new polytype measurements, and
the benchmarks do not get worse. The cost is the harmonisation fit described above. The analyses
done before the swap (`../laves_v/`, `../hcp_check/`, `validation/sensitivity_est_cross/`)
used Saunders 1998 and were not rerun. Only `laves_v`'s CrTaVW-type alloys contain Cr and Ti,
and in them the solvus moves by less than 15 K.

## Files

- `survey_crti.py` → `survey/features.csv`, `survey/map_*.csv.gz`: the phase-diagram survey of
  the eight sources and of the old RHEA9.
- `energetics.py` → `energetics.csv`: the Laves Cr:Ti endmembers and the bcc excess.
- `summary.csv`: the table above.
- `plot_crti.py` → `fig_crti_check.png`.
- `build_variant.py`, `check_variant_binaries.py`: build RHEA9 with another Cr–Ti set and check
  its 36 binaries. The variant TDBs are not kept; the release TDB equals the 24Flo-harmonised
  variant.
- `variants/`:
  - binary checks;
  - annealed benchmark runs and scores (`annealed_CrTi-*.csv/.md`);
  - the 4 as-cast Cr+Ti alloys (`ascast_CrTi_*.csv`, with the old 98Sau run);
  - `survey_harmonised/`: the survey of 24Flo and of its harmonised version.

```bash
D=build/sgte_sources
python build/crti_check/survey_crti.py build/crti_check/survey 98Sau=$D/CrTi-98Sau-LB.tdb ...   # (SGTE collection)
python build/crti_check/energetics.py build/crti_check/energetics.csv 98Sau=$D/CrTi-98Sau-LB.tdb ...
python build/harmonise_laves.py build/sgte_sources build/harmonised
cd build/crti_check && python build_variant.py CrTi-02Gho variants/RHEA9_CrTi-02Gho.tdb
```
