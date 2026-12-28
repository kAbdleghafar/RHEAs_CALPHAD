# Open CALPHAD databases for refractory high-entropy alloys: RHEA9-SGTE, RHEA10-SGTE (with Al) and RHEA6-SGTE

**Which file?** Alloys without Al: `database/RHEA9-SGTE.tdb`. Alloys with Al: `database/RHEA10-SGTE.tdb`, much less reliable (see below). `RHEA6-SGTE.tdb` is the older six-element version, kept because earlier results use it.

Two open thermodynamic databases (TDB), for Hf–Mo–Nb–Ta–Ti–Zr (**RHEA6-SGTE**) and for
Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr (**RHEA9-SGTE**), and scripts that add phase stability to the
[ML_RHEAs](https://github.com/kAbdleghafar/ML_RHEAs) screening (K. A. Abdelghafar, H. A. Aly, A. S. Hakeem, K. A. Askar, *DFT insights and physics-constrained machine learning for the elastic constants of BCC refractory high-entropy alloys*, Materialia (2026) 102987, doi:10.1016/j.mtla.2026.102987). RHEA9 contains RHEA6 except for
Hf–Nb (another published assessment), and Mo–Ta and Mo–Ti, which this work refits to DFT, to the available
thermochemistry and to the consensus of the published phase diagrams. These changes move the BCC
solvus of alloys that contain the pairs (see
[RHEA9-SGTE](#rhea9-sgte-cr-hf-mo-nb-ta-ti-v-w-zr)). It runs with
[pycalphad](https://pycalphad.org); no commercial software or database is needed.

**With aluminium:** `database/RHEA10-SGTE.tdb` is a first extension. It adds Al and B2 order to RHEA9 as a separate file. It is much less reliable than RHEA9: for alloys with four or more
elements it says correctly in 79 of 108 heat-treated states whether the alloy is a single bcc phase (66 when they were first calculated; always answering no: 69), and it finds B2 in only 3 of 22 states. Use the phase `B2_BCC` in place of `BCC_A2` for alloys with Al. Details: [`build/al/README.md`](build/al/README.md).

**How to cite.** K. Abdelghafar, *RHEA9-SGTE: an open CALPHAD database for refractory high-entropy alloys, with a first extension to Al (RHEA10-SGTE)*, version 1.0.1, Zenodo, doi:10.5281/zenodo.25627993 (this DOI always leads to the newest version). Please also cite Hallstedt (2025) and the assessments of the systems you use; the header of each database file names them.

**Open work is pinned in [`TASKS.md`](TASKS.md).**

## Use it without programming

A small app shows the melting range, the stable phases against temperature and their compositions for any alloy of the nine elements, also with Al, and tells how reliable the result is. Results with Al are much less reliable.
It needs Python 3.11 or newer and runs in your browser:

```
pip install -r gui/requirements.txt
streamlit run gui/app.py
```

![The app: phases of HfNbTaTiZr against temperature](gui/screenshot.png)

More in [`gui/README.md`](gui/README.md).

## Contents

| Path | Description |
|---|---|
| `database/RHEA6-SGTE.tdb` | The database: 6 elements, 7 phases (LIQUID, BCC_A2, HCP_A3, FCC_A1, C15_LAVES, C36_LAVES, OMEGA_C32), 141 parameters. |
| `database/RHEA6-SGTE_provenance.csv` | Source binary dataset for every parameter. |
| `build/build_tdb.py` | Rebuilds the database from the 15 source files. Checks that the unary functions, phase definitions and parameters of each source agree. |
| `database/RHEA9-SGTE.tdb` | The 9-element database: 8 phases (adds C14_LAVES), 521 parameters (36 binaries; 29 parameters from four ternary systems). |
| `database/RHEA9-SGTE_provenance.csv` | Source dataset (or estimate) for every RHEA9 parameter. |
| `build/build_rhea9.py` | Rebuilds RHEA9 from the 36 source files; same checks as `build_tdb.py`, plus the Laves rules below. |
| `build/harmonise_laves.py`, `build/harmonised/` | Puts the Cr–Hf and W–Zr Laves descriptions on the common convention; harmonised files and fitted values (`HARMONISATION.txt`). |
| `build/compare_binary.py` | Compares the phase diagram of a binary in two databases. |
| `build/sgte_sources/` | The 36 binary TDB files from the SGTE collection, with SHA-256 sums. |
| `validation/check_binaries.py` | Checks that the merged database reproduces each source binary. |
| `validation/check_binaries9.py`, `binary_reproduction9.csv` | The same for RHEA9: 36 binaries, 0 mismatches. |
| `validation/harmonised_vs_source.txt` | Cr–Hf and W–Zr: harmonised vs. original phase diagrams. |
| `validation/mpea_ascast_9el*.csv`, `compare_ascast.py`, `ascast_validation.md` | 62 as-cast alloys from the MPEA dataset vs. RHEA9 predictions. |
| `validation/curation/` | Curation of the as-cast labels: one row per observation (alloy, paper), cross-check against other compilations, labels checked against the papers where reachable, and measured vs. RHEA9 bcc + bcc phase compositions. |
| `validation/mota_switch/` | Effect of the Mo–Ta switch (Kaufman 1991 → Turchi 2005) and of the Ti–Nb–Ta ternary on equiatomic and as-cast alloys. |
| `build/dft_sqs/` | RHEA9 bcc binaries checked against the 252 SQS DFT energies of ML_RHEAs. |
| `build/hfzr_check/` | The nine Hf/Zr binaries vs DFT: survey of 21 assessments, DFT-shifted variants, phase-diagram test; result: all kept. |
| `build/mota_refit/`, `validation/mota_refit/` | Mo–Ta refit: survey of six assessments, fit to DFT, the 1200 K thermochemistry and the consensus lens, the refitted TDB, figure, DFT functional test (`dft_b2/`), and its effect on RHEA9. |
| `build/timo_refit/`, `validation/timo_refit/` | Mo–Ti refit: survey of eight assessments, fit to DFT and the consensus phase diagram, the refitted TDB, figure, and its effect on RHEA9. |
| `build/ternary/` | Ternary parameters: rule, DFT data (Marker et al. 2018), scripts, and the list of adopted/candidate/rejected parameters. |
| `build/tnt_fit/` | Ti–Nb–Ta bcc ternary checked on the RHEA9 binaries: DFT, Na & Warnes 823 K data (digitized), HfNbTaTiZr. No ternary adopted; Marker's rejected (it opens a bcc gap at 1073–1273 K). |
| `build/tmt_fit/`, `validation/tmt_fit/` | Ti–Mo–Ta bcc ternary fitted on the RHEA9 binaries: DFT ternary excess, Nikitin 873 K data (digitized), scan of L0, figure, and its effect on RHEA9. Adopted L0 = +20000. |
| `build/hcp_check/` | Ti-corner hcp (α-Ti) solvus: Mo and Ta α solubility vs binary data and assessments, Ti–Mo–Ta corner at 873 K vs Nikitin. RHEA9 unchanged; no hcp ternary. |
| `validation/annealed/` | Annealed-alloy benchmark: 103 entries for heat-treated alloys (primary references), RHEA9 phases at the anneal temperature. Class accuracy 0.89 on 92 scored entries. |
| `build/crti_check/` | Cr–Ti: the eight open assessments compared (polytypes, invariants, Cr₂Ti enthalpy vs PBE), two RHEA9 variants benchmarked. Result: Flores 2024 (harmonised) replaces Saunders 1998. |
| `build/laves_v/` | Why RHEA9 misses the V- and W-Laves: driving forces, binary checks, endmember sensitivity, and C15 DFT (`dft/`, PBE, 22 cells). Result: a ternary description is needed; DFT is too inaccurate for it; RHEA9 unchanged. `vw_sensitivity/`: what stable V- and W-Laves phases would gain on the benchmarks (best case: annealed class 0.89 → 0.90, phase type 18 → 25 of 41, as-cast nothing). |
| `build/hfnbtatizr_split/` | Why RHEA9 split HfNbTaTiZr at 1173 K: solvus sensitivity to every binary and ternary, tested on Hf–Nb, Hf–Ta, Ta–Ti–Zr and Nb–Ti–Zr data. Hf–Nb replaced (Ghosh 2002); solvus 1288 → 1208 K. |
| `build/vw_check/` | V–W refit: DFT enthalpy, liquid fitted to the solidus of Rudy (1969); replaces Bratberg 2005, whose bcc enthalpy has the wrong sign. |
| `build/tiw_check/` | Ti–W: five assessments against the gap and melting data of Rudy (1969) and DFT with a corrected bcc-Ti reference. Spitaler & Romaner (2025) replaces Jonsson (1996) in RHEA9. |
| `build/mov_check/` | Mo–V: three assessments compared, and the refit to DFT and the measured melting range used in RHEA9. Includes all 36 binaries against DFT. |
| `build/hcp_nbtivzr/` | The hcp phase reported in annealed NbTiVZr alloys: not an equilibrium phase of the metals. No hcp parameter; RHEA9 unchanged. |
| `build/crnbv_ternary/` | The ternary C15/C14 parameter for Cr–Nb–V, fitted to measured tie-lines at 1623 K, with tests on other data. |
| `build/vzr_ternary/` | V–Zr, Nb–V–Zr and Ti–V–Zr fitted to or taken from published ternary data (Sun 2024, Cui 2016). Adopted in RHEA9. |
| `validation/binary_reproduction.csv` | The result: 15 binaries, 0 mismatches. |
| `validation/equiatomic_HfMoNbTaTiZr*.csv` | Predictions for six as-cast equiatomic alloys from the literature. |
| `validation/annealed_HfNbTaTiZr.py`, `*_output.txt` | Phases and phase compositions of HfNbTaTiZr at 427–1227 °C, compared with annealing studies. |
| `gui/` | Browser app for RHEA9 and, with Al, RHEA10: one alloy, a list of alloys, binary diagrams, reliability. |
| `calphad_screen.py` | Screens a list of compositions. Outputs liquidus, solidus, freezing range, solvus, the single-BCC window below the solidus, and the phases at 800, 1000 and 1200 °C. |
| `analyse_screening.py` | Merges the screening with `pareto_updated.xlsx` and recomputes the Pareto fronts and shortlist, both with and without the phase-stability filter. |
| `make_figures.py` | Draws the two summary figures. |
| `data/pareto_updated.xlsx` | The 1000 screened compositions with E, G/B, σy and Pareto flags, copied from ML_RHEAs (CC BY 4.0). |
| `results/` | Screening output for the 1000 compositions, `SUMMARY.md` and figures. **Calculated with RHEA6 and an early version of the code, not with RHEA9.** |
| `results/rhea9_front/` | The 172 front alloys screened again with RHEA9: the solvus changes by up to about 300 K, and 4 of the 13 shortlist alloys that are single bcc at 1273 K are different. |
| `feasibility/` | How many experimentally characterised as-cast alloys open datasets provide for an ML phase classifier, by element set (6, 9, 9 + Al). See `feasibility/README.md`. |
| `ml/` | As-cast phase classifier (single BCC vs multiphase) on 200 reliable alloys vs. CALPHAD alone, with grouped cross-validation; the T0(bcc/hcp) martensite criterion and a Scheil solidification model. See `ml/README.md`. |
| `strength/` | Separate study: do RHEA9 phases help to predict yield strength and hardness? (Not measurably; see `strength/README.md`.) |
| `validation/binary_diagrams.py`, `.csv` | Phase boundaries of the five binaries changed because of their mixing energy, RHEA9 and the assessment before (Fig. 2 of the paper). |
| `validation/raptor_comparison/` | RHEA9 against RAPTOR, the other open set of databases for these elements (DFT-based), on the same 92 heat-treated entries: 82 against 73 right. |
| `validation/melting/` | Calculated solidus and liquidus against published melting temperatures of alloys with three or more elements (Nb–Ti–Zr map, eight commercial alloys, HfNbTiVZr, MoNbTaWZr). The solidus is mostly too low, by 58 K on average in Nb–Ti–Zr. |
| `validation/primary_phase/` | First phase to solidify in 46 Cr–Nb–Ta and Cr–Nb–V alloys (two papers of 2026): 15 of 15 ternary Cr–Nb–Ta alloys and 16 of 23 Cr–Nb–V alloys right. Single bcc or not as cast: 36 of 38 (31 before the Cr–Nb–V parameter). |
| `build/al/` | The extension with Al (RHEA10): sources, build script, fits, DFT cells and all tests. |
| `make_release.py` | Makes the archive for Zenodo (everything except `paper/`). |
| `paper/` | (GitHub only) First draft of the paper (`manuscript.md`), its figures, references and a script that recomputes the main numbers. See `paper/README.md`. |
| `LICENSE`, `database/LICENSE`, `data/LICENSE` | MIT for code; CC BY 4.0 for the database and data. |

## Sources

The database merges 15 critically assessed binary descriptions. They come from the SGTE
collection of binary datasets:

> B. Hallstedt, *The SGTE collection of binary datasets*, Calphad 89 (2025) 102833,
> doi:[10.1016/j.calphad.2025.102833](https://doi.org/10.1016/j.calphad.2025.102833) (CC BY 4.0).

The collection offers several assessments for some pairs. One was chosen per pair, taking the
Landolt–Börnstein ("-LB") selection where it exists, because those datasets share one set of
unary functions and phase names.

| Binary | Dataset | Assessment |
|---|---|---|
| Hf–Mo | HfMo-02Sha-LB | G. Shao, Intermetallics 10 (2002) 429 |
| Hf–Nb | HfNb-96Fer-LB | A. Fernández Guillermet, J. Alloys Compd. 234 (1996) 111 |
| Hf–Ta | HfTa-95Fer-LB | A. Fernández Guillermet, Z. Metallkd. 86 (1995) 382 |
| Hf–Ti | HfTi-97Bit-LB | H. Bittermann, P. Rogl, J. Phase Equilib. 18 (1997) 24 |
| Hf–Zr | HfZr-02Bit | H. Bittermann, P. Rogl, J. Phase Equilib. 23 (2002) 218 |
| Mo–Nb | MoNb-80Che-LB | P.-Y. Chevalier, unpublished (1980) |
| Mo–Ta | MoTa-91Kau-LB | L. Kaufman, Calphad 15 (1991) 243 |
| Mo–Ti | MoTi-98Sau-LB | N. Saunders, COST 507 final report (1998) |
| Mo–Zr | MoZr-03Jer-LB | R. Jerlerud Pérez, B. Sundman, Calphad 27 (2003) 253 |
| Nb–Ta | NbTa-04Xio-LB | W. Xiong et al., Calphad 28 (2004) 133 |
| Nb–Ti | NbTi-01Zha-LB | Y. Zhang, H. Liu, Z. Jin, Calphad 25 (2001) 305 |
| Nb–Zr | NbZr-91Fer-LB | A. Fernández Guillermet, Z. Metallkd. 82 (1991) 478 |
| Ta–Ti | TaTi-98Sau-LB | N. Saunders, COST 507 final report (1998) |
| Ta–Zr | TaZr-95Fer-LB | A. Fernández Guillermet, J. Alloys Compd. 226 (1995) 174 |
| Ti–Zr | TiZr-94Har-LB | K.C. Hari Kumar, P. Wollants, L. Delaey, J. Alloys Compd. 206 (1994) 121 |

**Licence.** The database is distributed under CC BY 4.0, the same licence as its source. When
you use it, cite Hallstedt (2025) and the binary assessments above. The changes made in merging
are listed in the TDB header (`database/LICENSE`). The scripts are MIT (`LICENSE`).

## Changes made in merging

- Shared unary functions, phase site ratios and repeated parameters were checked to be
  identical in every source. `build_tdb.py` stops if they are not.
- The constituent lists of shared phases are the union of the binaries.
- C15_LAVES is modelled in two binaries: Hf–Mo (HfMo₂) and Mo–Zr (ZrMo₂), both as
  (A,B)₂(A,B)₁ with Mo on the first sublattice. The merged phase is (Hf,Mo,Zr)₂(Hf,Mo,Zr)₁.
  Its HF:ZR and ZR:HF endmembers have no source, since Hf–Zr has no Laves phase. They are
  **estimated** as site-weighted averages of the HF:HF and ZR:ZR endmembers, i.e. no added
  stability.

## Validation

1. **The merge is exact.** Each of the 15 binaries was calculated with the merged database and
   with its source file, on 25 compositions × 21 temperatures (500–3500 K). The stable phase sets
   match at all 7,875 points and the Gibbs energies differ by 0 J/mol
   (`validation/binary_reproduction.csv`). The binaries therefore carry the experimental
   validation of their original assessments.
2. **As-cast equiatomic alloys.** The six alloys in
   [Effects of Mo, Nb, Ta, Ti, and Zr on Mechanical Properties of Equiatomic Hf-Mo-Nb-Ta-Ti-Zr Alloys](https://pmc.ncbi.nlm.nih.gov/articles/PMC7514121/)
   (HfMoNbTaTiZr and its five quinaries) were single-phase BCC as cast, with Ta- and Mo-rich
   dendrites. The database predicts a single-BCC field 570–1180 K wide directly below the
   solidus for all six. That is consistent with single-phase BCC after fast solidification.
   It also predicts a 166–316 K freezing range, which agrees with the observed dendritic
   segregation (`validation/equiatomic_HfMoNbTaTiZr_calphad.csv`). At lower temperatures it
   predicts that these alloys decompose into a (Nb,Ta,Mo)-rich BCC and a (Hf,Zr,Ti)-rich BCC
   or HCP phase. As-cast data cannot test that part.
3. **Annealed HfNbTaTiZr.** Long anneals show decomposition of the single-phase alloy into a
   Nb–Ta-rich BCC and Hf–Zr-rich phases with two crystal structures, depending on temperature.
   At 700 °C the Hf–Zr-rich phase is HCP. Sources:
   [Schuh et al., Acta Mater. 142 (2018) 201](https://doi.org/10.1016/j.actamat.2017.09.035) and
   [Chen et al., Scripta Mater. 158 (2019) 50](https://doi.org/10.1016/j.scriptamat.2018.08.032).
   The database predicts the following (`validation/annealed_HfNbTaTiZr_output.txt`):
   - below about 700 °C: Nb–Ta-rich BCC + (Hf,Zr,Ti)-rich HCP;
   - about 730–1000 °C: Nb–Ta-rich BCC + Hf–Zr-rich BCC;
   - above about 1015 °C: single BCC.

   The phases and the direction of partitioning agree with these experiments, but the split starts at
   too high a temperature: protected from oxygen, the alloy stays single bcc for 1000 h at 900 °C
   ([Poulain et al., Acta Mater. 280 (2024) 120295](https://doi.org/10.1016/j.actamat.2024.120295)). The same paper shows that
   oxygen alone can cause the hcp + bcc decomposition, so the earlier anneals may be affected.

## Results for the 1000 ML_RHEAs compositions

Full tables are in `results/SUMMARY.md`, and all calculated values per alloy are in
`results/calphad_screening_ranked.csv`. The fronts and the shortlist are recomputed exactly as
in `sigma_y.py` and match the flags in `pareto_updated.xlsx`:
- 2-objective front: 41 alloys;
- 3-objective front: 172 alloys;
- shortlist (3-objective front with σy > 1200 MPa and G/B < 0.35): 71 alloys.

| Set | Alloys | Single-BCC window ≥ 100 K below solidus | Single BCC at 1200 °C | at 1000 °C | at 800 °C |
|---|---:|---:|---:|---:|---:|
| All compositions | 1000 | 992 | 785 | 578 | 377 |
| 2-objective front (E, G/B) | 41 | 41 | 41 | 40 | 40 |
| 3-objective front (+ σy) | 172 | 168 | 120 | 102 | 84 |
| Shortlist | 71 | 69 | 28 | 13 | 6 |

![Equilibrium phases at 1000 °C](results/fig_phase_class_by_set.png)

- **Nearly every composition can be homogenised as single BCC.** Only 8 of 1000 lack a
  single-BCC window of at least 100 K below the solidus.
- **Two of them are the highest-σy alloys on the 3-objective front,** Zr18.75Mo68.75Ta12.5 and
  Zr12.5Mo71.875Ta6.25Hf9.375. Both are predicted to be BCC + C15 Laves (ZrMo₂ type) right up
  to the solidus, so they cannot be made single-phase. Neither is on the shortlist, since both
  have G/B above 0.35.
- **Most of the shortlist is not stable at service temperatures.** Only 13 of the 71 shortlist
  alloys are single BCC in equilibrium at 1000 °C, and 6 at 800 °C. 11 contain Laves at
  1000 °C and 19 at 800 °C; most of the others split into two BCC phases or form HCP.
- **The strongest predictions sit in the Mo-rich, Zr- or Hf-bearing region,** where Laves and
  BCC miscibility gaps form on cooling. For service at 800–1000 °C, the 13 shortlist alloys
  that stay single BCC at 1000 °C (listed in `SUMMARY.md`) are the safer candidates.

![σy vs G/B by phase state at 1000 °C](results/fig_sigma_y_vs_pugh.png)

## Limitations

- **Few ternary parameters.** RHEA6 has none. RHEA9 has 29, for Ti–Mo–Ta, Ti–V–Zr, Nb–V–Zr and Cr–Nb–V (`build/tmt_fit/`,
  `build/vzr_ternary/`, `build/crnbv_ternary/`). Otherwise multicomponent solution phases are extrapolated from the binaries (Muggianu). This is adequate for ranking compositions, but expect errors of
  roughly 50–150 K in solvus temperatures and in the extent of miscibility gaps. Published
  ternary assessments, such as Marker et al., Calphad 61 (2018) 72 for Ti–Mo–Nb–Ta–Zr, are not
  in the open SGTE collection.
- **Laves phases dissolve only Hf, Mo and Zr.** Real Laves phases dissolve some Nb, Ta and Ti,
  which would stabilise them slightly, so Laves solvus temperatures are probably somewhat
  underestimated.
- **The two estimated C15 endmembers** (HF:ZR, ZR:HF) matter only for alloys where Hf and Zr
  share the Laves phase.
- **BCC_A2 is disordered only;** no B2 ordering is modelled. The OMEGA_C32 phase is the Nb–Ti
  description only.
- **These are equilibrium predictions.** Decomposition at 800–1000 °C can be slow. The
  feasibility criterion therefore asks only for a single-BCC field below the solidus
  (homogenise and quench); low-temperature stability is reported, not required.

## Numerical method

Six-component equilibria with miscibility gaps are easy to get wrong: a single calculation from
a random starting grid can miss a second BCC phase. In tests, both default and dense sampling
missed it at random. `calphad_screen.py` avoids this as follows:

- It scans 700–3400 K in 50 K steps (Ta melts at 3290 K).
- It repeats the scan, each time adding every phase composition found so far (at any
  temperature) as a starting point, and keeps the lowest Gibbs energy at each temperature,
  until nothing improves.
- It locates the boundaries by bisection to 5 K.
- It rechecks the grid with all compositions collected.

Remaining numerical uncertainty is about ±35 K for solvus temperatures near the top of a
miscibility gap; this was measured by changing the sampling density. Alloys with single-BCC
grid points below their solvus are flagged in `single_bcc_points_below_solvus`.

In the 1000-alloy run, 951 alloys were calculated with the default base sampling
(`--pdens 500`). The 49 that were flagged were re-run with `--pdens 2000`; the column `pdens`
records which setting each alloy used. After the re-run:
- 18 alloys still have isolated single-BCC grid points below their solvus; one of them,
  Ti3.125Zr31.25Nb31.25Mo34.375, is on the shortlist;
- 1 of the 3000 reported phase assemblages (1000 alloys × 3 temperatures) is single BCC below
  its own solvus;
- 1 alloy, Zr43.75Mo21.875Ta34.375, changed feasibility class, its window going from 178 K to
  56 K.

## RHEA9-SGTE (Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr)

RHEA9 adds Cr, V and W. It contains all 36 binaries of the nine elements: 12 of the 15 of
RHEA6 unchanged, Hf–Nb from another assessment, Mo–Ta and Mo–Ti refitted in this work, and the 21 below. V–Zr (Cui 2016) and Ti–W (Spitaler 2025) are transcribed from papers, Mo–V and V–W are refitted; the others come from the same SGTE
collection (Hallstedt 2025, CC BY 4.0).

| Binary | Dataset | Assessment |
|---|---|---|
| Cr–Hf | CrHf-10Pav, **harmonised** | J. Pavlů, J. Vřešťál, M. Šob, Calphad 34 (2010) 215 |
| Cr–Mo | CrMo-88Fri-LB | K. Frisk, P. Gustafson, Calphad 12 (1988) 247 |
| Cr–Nb | CrNb-93Cos-LB | J.G. Costa Neto et al., Calphad 17 (1993) 219 |
| Cr–Ta | CrTa-93Dup-LB | N. Dupin, I. Ansara, J. Phase Equilib. 14 (1993) 451 |
| Cr–Ti | CrTi-24Flo, **harmonised** | A. Flores, S. Chatain, P. Fossati, F. Stein, J.-M. Joubert, J. Phase Equilib. Diffus. 45 (2024) 417 (replaces Saunders 1998, below) |
| Cr–V | CrV-92Lee-LB | B.-J. Lee, Z. Metallkd. 83 (1992) 292 |
| Cr–W | CrW-88Gus-LB | P. Gustafson, Calphad 12 (1988) 277 |
| Cr–Zr | CrZr-98Zen-LB | K. Zeng, M. Hämäläinen, I. Ansara, COST 507 final report (1998) |
| Hf–V | HfV-05Ser | C. Servant, J. Phase Equilib. Diffus. 26 (2005) 39 |
| Mo–V | MoV-26fit, **refitted** | this work (`build/mov_check/`), starting from W. Yang et al., J. Alloys Compd. 857 (2021) 157509 |
| Nb–V | NbV-94Har-LB | K.C. Hari Kumar, P. Wollants, L. Delaey, Calphad 18 (1994) 71 |
| Ta–V | TaV-04Dan-LB | C.A. Danon, C. Servant, J. Alloys Compd. 366 (2004) 191 |
| Ti–V | TiV-02Gho-LB | G. Ghosh, J. Phase Equilib. 23 (2002) 310 |
| V–W | VW-26fit, **refitted** | this work (`build/vw_check/`), starting from J. Bratberg, Z. Metallkd. 96 (2005) 335 |
| V–Zr | VZr-16Cui (`build/vzr_ternary/`) | J. Cui et al., Calphad 55 (2016) 189; transcribed here |
| Hf–W | HfW-02Sha-LB | G. Shao, Intermetallics 10 (2002) 429 |
| Mo–W | MoW-88Gus-LB | P. Gustafson, Z. Metallkd. 79 (1988) 388 |
| Nb–W | NbW-97Hua-LB | W. Huang, M. Selleby, Z. Metallkd. 88 (1997) 55 |
| Ta–W | TaW-01Kau-LB | L. Kaufman, P.E.A. Turchi, W. Huang, Z.-K. Liu, Calphad 25 (2001) 419 |
| Ti–W | TiW-25Spi (`build/tiw_check/`) | T. Spitaler, L. Romaner, Calphad 91 (2025) 102872; transcribed here |
| W–Zr | WZr-05Che-LB, **harmonised** | P.-Y. Chevalier, unpublished (2005) |
| Hf–Nb (replaces RHEA6's) | HfNb-02Gho | G. Ghosh, A. van de Walle, M. Asta, G.B. Olson, Calphad 26 (2002) 491 (`build/hfnbtatizr_split/`) |
| Mo–Ta (replaces RHEA6's) | MoTa-26fit, **refitted** | this work (`build/mota_refit/`), starting from L. Kaufman, Calphad 15 (1991) 243 |
| Mo–Ti (replaces RHEA6's) | MoTi-26fit, **refitted** | this work (`build/timo_refit/`), starting from N. Saunders, COST 507 (1998) |

Hf–V has no LB dataset; the Servant (2005) assessment uses the same unary data and Laves
convention. The LB set for V–Zr models ZrV₂ as a stoichiometric phase that could not share the C15
phase, and Servant's V–Zr puts the eutectoid at 1046 K (measured: about 1070 K), so Cui et al. (2016)
is used (`build/vzr_ternary/`).

### Harmonising the Laves phases

Eleven of the 36 binaries have Laves phases (C15, C14, C36). For a Laves phase to be shared by
all of them, every source must describe the pure endmembers (e.g. HF:HF) the same way.
The LB datasets all use one convention, G(i:i) = 3·GHSER_i + 15000 J per mole of formula
units, so it is adopted throughout. Three sources had to be adapted (`build/harmonise_laves.py`):

- **Cr–Hf** (Pavlů 2010) uses DFT-based endmembers. The pure endmembers and HF:CR are replaced
  by the convention; G(CR:HF), the energy of stoichiometric HfCr₂, is kept. The two
  antisite interactions of each Laves phase are refitted so that the phase's Gibbs energy
  matches the source over x(Hf) = 0.28–0.40, 800–2200 K (rms 68 J/mol, max 154 J/mol).
  Result: the phase sets of the original and harmonised Cr–Hf diagrams agree at 99.7% of grid
  points (800–2600 K). The C15 and C14 composition limits move by at most 0.003, and the C14
  melting range moves down by at most about 30 K (`validation/harmonised_vs_source.txt`).
- **Cr–Ti** (Flores 2024) has DFT-based pure endmembers (+70 to +86 kJ per formula unit). It
  is treated like Cr–Hf, for C14, C15 and C36 (rms 77–82 J/mol, max 439 J/mol). The
  polytype transitions move by at most 32 K and the tie-lines by at most 0.004
  (`build/crti_check/`).
- **W–Zr** (Chevalier 2005) models ZrW₂ as a line compound W2ZR_C15. It is folded into
  C15_LAVES as the W:ZR endmember. ZR:W follows the zero-reciprocal rule, and two antisite
  interactions (144.6 kJ/mol) keep the composition range at 1/3 ± 0.005 up to 2000 K.
  The original and harmonised diagrams agree at 99.9% of grid points.

The merged Laves phases are C15 (all 9 elements on both sublattices), C14 (Cr, Hf, Nb, Ta, Ti,
V, Zr) and C36 (Cr, Hf, Mo, Ti, Zr). Of their 81, 49 and 25 endmembers, 83 have no source and are
**estimated**:
- G(i:i) = 3·GHSER_i + 15000 (the convention);
- G(i:j) = 2·GHSER_i + GHSER_j + 60000 for pairs whose binary has no such Laves phase.

The plain convention (+15000) for those cross endmembers is not enough. With it, a false Laves phase
becomes stable in six binaries (Cr–W, Hf–Nb, Hf–Ta, Hf–V, Ta–Zr, Ti–W), and with +30000 still in four
(Cr–W, Hf–Nb, Ta–Zr, Ti–W). With +45000 or more, all 36 binaries are reproduced. +60000 is used, which
leaves a margin for multicomponent alloys, where a Laves phase gains more configurational entropy than
in a binary. The choice hardly matters: with +45000 or +90000, the solidus of the 33 as-cast Cr/V/W
alloys changes by at most 19 K and the solvus by at most 34 K, and no alloy changes class. On the
annealed benchmark +90000 changes nothing, and +45000 corrects two borderline entries (83 instead of 81
of 92). Repeated with the final database (`validation/sensitivity_est_cross/`).

Other changes: the A2_BCC/B2_BCC order–disorder description of Ta–W is left out (the LB
selection does not include it), and 8 parameters that two sources give with different
temperature limits only keep the widest range.

### RHEA9 validation

1. **The merge is exact.** All 36 binaries are reproduced: 18,900 grid points
   (25 compositions × 21 temperatures × 36 binaries), with no phase-set mismatches and
   0 J/mol difference in Gibbs energy (`validation/binary_reproduction9.csv`). For Cr–Hf,
   Cr–Ti and W–Zr the reference is the harmonised file.
2. **RHEA9 vs RHEA6.** With the RHEA6 Mo–Ta (Kaufman 1991), RHEA9 gives the same liquidus,
   solidus, solvus and phases as RHEA6 for the six equiatomic Hf–Mo–Nb–Ta–Ti–Zr alloys: the
   extra Laves constituents and estimated endmembers change nothing in the six-element space.
   Mo–Ta decides the BCC solvus of alloys with both Mo and Ta, through a Mo–Ta-rich /
   Hf–Zr–Ti-rich BCC split. An intermediate RHEA9 used Turchi 2005 Mo–Ta (−18 kJ/mol at
   x = 0.5 at all temperatures), which raised that solvus by 300–700 K over Kaufman 1991
   (−4.75 kJ/mol); in HfMoTaTiZr the split reached the solidus (`validation/mota_switch/`).
   The released RHEA9 uses the Mo–Ta refit (−10 kJ/mol from 1200 to 2100 K, below). It
   puts the solvus of the equiatomic Mo+Ta alloys 150–470 K below the Turchi values and
   60–240 K above Kaufman 1991 with the same Mo–Ti (`validation/mota_refit/`). The Mo–Ti
   refit (below) lowered the solvus of alloys with Ti and Mo by 20–210 K
   (`validation/timo_refit/equiatomic_after_refit.csv`).
3. **As-cast alloys.** 62 unique as-cast alloys from the MPEA dataset (Borg et al., Sci. Data
   7 (2020) 430; Apache-2.0) fall inside the nine elements: 29 with only the six original
   elements, 33 with Cr, V or W (`validation/mpea_ascast_9el*.csv`, `ascast_validation.md`).
   Prediction: single BCC is possible if there is a single-BCC window of at least 100 K below
   the solidus, as in the 1000-alloy screen. The labels were curated against the papers where
   these could be reached (`validation/curation/`):
   - 20 alloys checked;
   - five changed class: HfTiZr becomes single hcp, HfNbTiVZr bcc + an
     unknown metastable phase, the two W alloys bcc + bcc instead of bcc + Laves, and CrNbTaTi bcc + Laves;
   - two are in conflict between papers (NbTaTiZr and CrNbTaTi) and count as multiphase by the
     tie rule.

   | | predicted single BCC | predicted not |
   |---|---|---|
   | observed single BCC (49) | 49 | 0 |
   | observed multiphase (13) | 9 | 4 |

   - The criterion is reliable for single-BCC alloys (49 of 49).
   - CrNbTaTi is disputed. The database puts C15 at the solidus. Coury et al. (2018) report
     single bcc as cast; Gupta et al. (2024) find C15 Laves already as cast. Both report
     Laves after annealing (item 4). With Coury's label alone the table is 49|1 / 9|3.
   - HfMoTaTiZr and CrMoTaTi were misses with Turchi Mo–Ta (windows 41 and 53 K); with the
     Mo–Ta refit they have 531 and 238 K.
   - All four multiphase alloys it detects get the right second phase:
     - CrNbTaTi: C15 Laves from the solidus (disputed, above).
     - CrHfNbTiZr: C15 Laves from the solidus.
     - HfNbTaTiWZr and HfMoNbTaTiWZr: a second bcc from the solidus. The paper (Wang et al.
       2019) finds two disordered bcc phases, not Laves as the MPEA dataset says.
   - It does not detect most multiphase as-cast alloys. Each of the 9 misses has a documented
     non-equilibrium origin (martensite, solidification segregation or a metastable phase):
     - 3 are Hf–Ti–Zr–Ta alloys with 12–17% Ta, bcc + hcp. The database places HCP or a second
       BCC below a solvus of 1080–1190 K. The paper (Huang et al. 2017) shows that the hcp forms
       by a diffusionless bcc → hcp transformation on cooling, which equilibrium cannot describe.
     - HfTiZr is single hcp. The database predicts bcc down to 1217 K and hcp below; it is the
       same transformation.
     - 4 are bcc + bcc from solidification segregation. The database predicts a second bcc
       below a solvus of 1060–1530 K:
       - TaTiZr and two Nb–Ta–Ti–Zr variants: two or three bcc phases attributed to
         microsegregation, with Ta-rich grain-boundary precipitates (Entropy 21 (2019) 114, no
         heat treatment). The same paper finds two bcc phases in equiatomic NbTaTiZr, but Todai
         et al. (2017) and Nguyen et al. (2018) find one, so it counts as single bcc.
       - MoNbTaTiZr: Ta–Mo–Nb-rich dendrites and a Ti–Zr-rich interdendritic bcc (Todai et al.
         2017; Wang & Xu 2017). The solvus is 531 K below the solidus (228 K with Turchi Mo–Ta,
         609 K with Kaufman Mo–Ta and Saunders Mo–Ti). The two phases persist after 168 h at
         1273 K, which RHEA9 predicts (item 4).
     - HfNbTiVZr: bcc + an unknown metastable phase that dissolves within 600 s at 573 K
       (Fazakas et al. 2014). It is not Laves as the MPEA dataset says; the HfV₂ Laves appears
       only after annealing at 1173 K.
   - The measured dendrite and interdendrite compositions follow the RHEA9 bcc + bcc tie-lines
     (`validation/curation/out/phase_compositions.csv`).
     - The partition ratios (dendrite / interdendrite) have the same order, measured and
       calculated: Ta > Mo > Nb > 1 > Ti > Zr in MoNbTaTiZr; W > Ta ≈ Nb > 1 > Ti > Hf > Zr in
       the two W alloys, with Mo close to 1 (1.05 measured, 1.28 at 1873 K).
     - In MoNbTaTiZr the measured ratios of Ti, Zr and Ta lie between the RHEA9 tie-lines at
       1473 and 1273 K. Nb and Mo partition less than RHEA9 predicts at either temperature
       (measured 1.7 and 1.8; RHEA9 1.8 and 2.3 at 1473 K).
     - In the W alloys RHEA9 partitions more strongly than measured, even at 1873 K (180 K
       below the solidus). That paper's own TCHEA1 calculation opens the bcc gap at 2013 K;
       RHEA9 opens it at the solidus, 2052 K.
   - The solvus/solidus ratio separates single-BCC and multiphase as-cast alloys only weakly:
     ROC AUC 0.72 across all 62 alloys (0.69 with CrNbTaTi as single bcc) and 0.58 within the six
     original elements. It was 0.75 before the V–Zr change (`build/vzr_ternary/`), which raises the
     solvus of single-bcc alloys with V and Zr. For the
     intermediate versions: 0.66 / 0.45 with Turchi Mo–Ta and Saunders Mo–Ti, 0.69 / 0.48 with
     Turchi Mo–Ta and the Mo–Ti refit, 0.70 / 0.53 with Kaufman Mo–Ta and Saunders Mo–Ti
     (`validation/timo_refit/`, `validation/mota_refit/`). Accuracy is 0.85 (0.84 with
     CrNbTaTi as single bcc).
   - **A martensite criterion from the same database** (`ml/`): T0(bcc/hcp) is the temperature
     below which hcp has a lower Gibbs energy than bcc at the alloy composition.
     - It is 675–1165 K for the four martensitic alloys and at most 445 K for all 49
       single-bcc alloys.
     - Adding "or T0 > 600 K" to the window rule finds 8 of the 13 multiphase alloys instead
       of 4, with no false alarm. Balanced accuracy becomes 0.81 and MCC 0.75
       (from 0.65 and 0.51).
     - What remains missed is the segregation bcc + bcc and the metastable phase in HfNbTiVZr.
   - **Machine learning does not improve on this yet** (`ml/`).
     - The models were trained on 200 alloys (37 multiphase), after dropping 18 unreliable
       ones: sintered, untraceable or with self-contradictory labels. They used composition,
       empirical descriptors, and RHEA9 features including T0 and a Scheil simulation, with
       grouped cross-validation.
     - No model is reliably better than CALPHAD alone on the 82 alloys with checked labels. The rule with T0
       has the best MCC (0.61, against 0.44 for the best model). The best AUC difference is +0.14 (95 % interval +0.03 to +0.26)
       since the Mo–V changes, but the gain comes from fragile yes/no features that flipped in 12 alloys (`ml/README.md`).
     - 22 of these alloys (four papers, 2024–2025) were new to the project. RHEA9 finds the C15
       Laves in all five HfMoTaTiZrCr_x alloys and gives no false alarm on eight single-bcc
       Nb–Ti–V–Zr alloys. It misses four bcc + bcc alloys and five with doubtful phases.
     - Scheil reproduces the measured MoNbTaTiZr dendrite / interdendrite compositions. Its
       segregation spread does not predict which alloys are reported as bcc + bcc.

4. **Annealed alloys** (`validation/annealed/`). 103 entries: 29 from the compilation of
   Omprakash et al. (arXiv:2611.26866, 2026), 74 from papers read in full. RHEA9 phases were taken
   at the heat-treatment temperature; 11 entries that are probably not at equilibrium are excluded.

   | | predicted single BCC | predicted multiphase |
   |---|---|---|
   | observed single BCC (51) | 49 | 2 |
   | observed multiphase (41) | 8 | 33 |

   - Accuracy is 0.89, and the second-phase type is right in 18 of 41 multiphase entries.
   - **Labels fixed first:** the labels of 50 scored entries were committed before the benchmark was run on them. Accuracy in that first run was 0.94
     (always predicting bcc: 0.72). For 43 of them no RHEA9 result of any kind existed: 40 were right. Most are Ta–Ti–Zr and Nb–Ti–Zr alloys annealed for 1000 h, where the
     measured phase compositions agree within 7 at.%.
   - **New weakness:** CrMoNbV. RHEA9 gives bcc + bcc instead of bcc + C15 at 1373–1473 K, because C15 is
     about 1 kJ/mol short of stable (4 before the Cr–Nb–V parameter, `build/crnbv_ternary/`). At 1673 K it is right (single bcc) since the Mo–V change (`build/mov_check/`).

   Of the first 45 entries (accuracy 0.79; 0.69 before the V–Zr change, `build/vzr_ternary/`):
   - Four of the eight missed second phases are V–Ti–Cr–Nb–Mo alloys with a doubtful hcp phase at 1473 K (Liang et
     al. 2025). The others are NbTiV2Zr, HfNbTiVZr, NbTiVZr at 1273 K, and CrNbTiW.
   - In NbTiVZr-type alloys RHEA9 now separates the bcc at 973 and 1073 K, and the Zr-rich phase is a second bcc. The papers call
     it hcp, but it was annealed above its transus, so the hcp probably comes from oxygen or cooling (`build/hcp_nbtivzr/`).
   - The one false second phase is HfNbTaTiZr at 1173 K: single bcc after 1000 h without oxygen pick-up (Poulain et al. 2024), bcc + bcc in RHEA9 (solvus 1208 K, 1288 K before the Hf–Nb change).
   - Seven of the eight Cr-rich alloys with a second phase are right, all with C15. CrNbTiW is single bcc in RHEA9: its solvus is 22 K below the 1673 K anneal (5 K above it before the Ti–W change, `build/tiw_check/`). The seven include CrNbTaTi, which has Laves at 1473 and 1673 K.
   - The wrong phases elsewhere are Laves phases with V or W (NbTiV2Zr, HfNbTiVZr, and the sintered CrTaVW family), plus hcp instead of a second bcc in nanocrystalline HfNbTaTiZr at 1073 K.
   - The ZrV₂ and HfV₂ binaries are right. The multicomponent Laves is 1.5–4.1 kJ/mol short, and the estimated V:Nb / V:Ti endmembers cannot close the gap without creating Laves in binary V–Nb / V–Ti (`build/laves_v/`). A ternary description is needed.

   Equilibrium CALPHAD can therefore tell whether an alloy can solidify as a single BCC phase.
   Whether it stays single phase as cast depends on transformations during cooling, which
   equilibrium does not describe. The as-cast data are too few (13 multiphase alloys) for firm
   statistics.

### Ternary parameters

`build/ternary/` holds the ternary work. It contains the rule (no ternary may compensate for a
binary error), the DFT data (Marker et al. 2018, bcc SQS for Ti–X–Y, X, Y = Mo, Nb, Ta, Zr),
the scripts, and `ternary_parameters.csv`, which lists every parameter considered with its
status. `build_rhea9.py` adds the rows marked `adopted`. **Adopted:**

- **Ti–Mo–Ta, bcc L0 = +20000 J/mol** (`build/tmt_fit/`). It was fitted on the RHEA9
  binaries after the Mo–Ti and Mo–Ta refits. DFT gives a positive ternary excess (ML_RHEAs SQS
  +21 ± 9 kJ/mol, Marker SQS +61). Nikitin's 873 K data (Ti corner: bcc+hcp, no bcc gap)
  allow at most about +25. Its effect on the as-cast set is small: the solvus of the 17 alloys
  with Ti, Mo and Ta moves by −55 to +36 K, and no prediction changes class.
- **Ti–V–Zr, bcc L0 = +26000 and liquid L0 = +13000 J/mol** (`build/vzr_ternary/`), fitted to 14 tie-lines
  and the DTA eutectic of Cui et al. (2016).
- **Laves phases in Nb–V–Zr and Ti–V–Zr** (`laves_parameters.csv`): the C15 and C14 parameters of Sun et al. (2024), and
  a fitted Ti:Zr endmember of C15. They reproduce 9 of 11 measured phase sets at 1473 K (0 before).

Not adopted:

- Ti–Mo–Ta (Marker 2018, −154731.2): rejected. On RHEA9 it opens a bcc gap at 1073–1273 K,
  and DFT has the opposite sign.
- Ti–Nb–Ta (Marker 2018): rejected (`build/tnt_fit/`). On the RHEA9 binaries, which are also
  Marker's, it opens a bcc miscibility gap inside Ti–Nb–Ta at 1073–1273 K. That gap is what
  raises the HfNbTaTiZr solvus to 1530 K, above the 1473 K at which the alloy is single BCC.
  No replacement is adopted: the two DFT sets disagree (ML_RHEAs ≈ 0, Marker negative), and
  the 823 K data prefer only a small positive value, within their scatter.
- The large positive Ti–Nb–Zr and Ti–Mo–Zr values implied by DFT contradict the experimental
  sections.

The DFT comparison did show that Mo–Ta was the largest binary error; it has been refitted
(below).

A second check uses the 252 SQS energies of ML_RHEAs (PBEsol) for all 15 Hf–Mo–Nb–Ta–Ti–Zr
pairs (`build/dft_sqs/`). The stable bcc elements (Mo, Nb, Ta) are held at computed
energies. A k-mesh test, run here with Quantum ESPRESSO, showed that the reference energies
are consistent with the SQS cells to within 1.2 kJ/mol. Findings:
- Ti–Mo was too repulsive in bcc by 8 kJ/mol at x = 0.5 (Saunders 1998); it has since been
  refitted (below), and the remaining difference is +0.8 ± 1.0 kJ/mol;
- Nb–Ta is right;
- Mo–Ta is −10.9 kJ/mol at x = 0.5, between Kaufman (−5) and Turchi (−19); it has since been
  refitted (below), and the remaining difference is +2.2 ± 0.7 kJ/mol in the pair parameter;
- the pairs that contain Hf or Zr are 1–6 kJ/mol (at x = 0.5) *more* repulsive in DFT than
  in RHEA9. They were checked against their phase diagrams and kept (below).
These are 0 K enthalpies, and Marker's PBE data disagree for some pairs, so a binary is
changed only where the phase diagram and thermochemistry allow it, as for Mo–Ti and Mo–Ta.
After both refits the rms difference over the 252 cells is 2.7 kJ/mol (4.1 before), and the
largest remaining errors are in the Hf/Zr pairs.

### Hf/Zr binaries: checked, kept

The nine binaries with Hf or Zr were checked against their phase diagrams
(`build/hfzr_check/`). All 21 SGTE assessments were mapped, together with each RHEA9 binary
shifted to the DFT bcc enthalpy.

- **The DFT shift contradicts the measured or agreed diagrams.** Examples:
  - Nb–Zr bcc gap top: 1240 → 1710 K (experiment about 1250 K);
  - Ti–Zr β-transus minimum: 880 → 1420 K (experiment 878 K);
  - Ta–Zr gap: reaches the solidus (experiment: top 1775–1780 °C, about 100 K below the
    solidus minimum);
  - Hf–Mo eutectic: −260 K.
- **Entropy cannot reconcile them.** Doing it through an excess entropy needs 2.7–5.6 J/mol/K
  for four pairs and still misses other invariants by 70–210 K. For Ta–Zr, Mo–Zr and Hf–Ti,
  where it roughly works, it leaves the bcc Gibbs energy at 1000–2000 K as it is in RHEA9.
- **The DFT signal itself is not robust.** It changes sign for all Hf pairs (and Ti–Zr) when
  the computed bcc Hf/Zr/Ti references replace the fitted ones, and Marker's PBE data point
  the other way for Nb–Zr, Ta–Zr and Ti–Zr.

All nine binaries are kept. Unlike Mo–Ti and Mo–Ta, their phase diagrams fix the
high-temperature bcc interaction, and the 0 K references for bcc Hf, Zr and Ti are
ill-defined (mechanically unstable).

![Hf/Zr check](build/hfzr_check/fig_hfzr_check.png)

### Mo–Ta refit

Mo–Ta is isomorphous, so its phase diagram cannot decide the bcc interaction; what matters for
RHEAs is the bcc excess Gibbs energy at 1500–2100 K, where the Mo–Ta-rich / Hf–Zr–Ti-rich
splits form. The six published assessments give −2 to −18 kJ/mol there (x = 0.5). The refit
(`build/mota_refit/`) rests on three observations:

- The three assessments with a temperature-dependent bcc interaction agree at 1200 K, where
  the EMF measurements were made: G_ex(0.5) = −10.1 ± 0.6 kJ/mol.
- They reach their large enthalpies (−18 to −21 kJ/mol) only with an excess entropy of −6 to
  −9 J/mol/K. That exceeds the ideal mixing entropy (5.76 J/mol/K), so the disordered solid
  solution would have zero or negative mixing entropy.
- DFT puts the random alloy at −10.9 kJ/mol (ML_RHEAs, PBEsol) to −15.6 (Marker, PBE). Ordered
  B2 MoTa is −18.4 kJ/mol (PBEsol, `build/mota_refit/dft_b2/`), so the large CALPHAD
  enthalpies resemble the ordered compound, not the solid solution.

The bcc and liquid interactions of the LB file were refitted to:
- the DFT enthalpies;
- G_ex at 1200 K (x = 0.25, 0.5, 0.75);
- the median liquidus and solidus of the six assessments.

| | Kaufman 1991 | Turchi 2005 | refit |
|---|---|---|---|
| bcc L0 (J/mol) | −19000 | ≈ −76000 | −44707 + 3.01 T |
| bcc ΔH_mix, x = 0.5 (kJ/mol) | −4.75 | −19.0 | −11.2 |
| bcc G_ex(0.5) at 1200 / 1800 K (kJ/mol) | −4.75 / −4.75 | −18.2 / −17.9 | −10.3 / −9.8 |
| lens vs consensus (rms) | | | 13 K |

Fits with PBEsol only, PBE only or no DFT give G_ex(0.5) = −9.3 to −10.6 kJ/mol over
1200–2100 K. The 1200 K target is inferred from the three assessments, not from the original
EMF data, which we could not obtain.

![Mo–Ta refit](build/mota_refit/fig_mota_refit.png)

### Mo–Ti refit

Saunders 1998 gives Mo–Ti a nearly ideal bcc (ΔH_mix = +0.5 kJ/mol at x = 0.5), while both DFT
sets give −7 to −9 kJ/mol. Of eight published assessments in the SGTE collection, the two that
match DFT (Jiang 2020, Daclan 2023) also add compounds or large temperature terms. The refit
(`build/timo_refit/`) keeps Saunders' lattice stabilities and refits eight interaction
coefficients (bcc L0, L1; liquid L0, L1; hcp L0) to

- the ML_RHEAs and Marker et al. DFT enthalpies (σ = 1.5 kJ/mol), and
- the median liquidus, solidus, β transus and α solvus of the eight assessments, which agree
  within 10–50 K, as driving-force residuals.

| | Saunders 1998 | refit |
|---|---|---|
| bcc L0 (J/mol) | +2000 | −32421 + 6.99 T |
| bcc L1 | −2000 | −12930 |
| DFT rms (kJ/mol) | 6.8 | 0.80 |
| ΔH_mix bcc, x = 0.5 (kJ/mol) | +0.5 | −8.1 |
| boundary rms vs consensus | | 9 K |

The refitted phase diagram stays within the spread of the published assessments, with no bcc
miscibility gap (in line with the ab initio result of Barzilai et al., Phys. Rev. Mater. 1
(2017) 023604, but against the gap of Terauchi et al. 1977). The targets are calculated
boundaries, not raw experimental data.

![Mo–Ti refit](build/timo_refit/fig_timo_refit.png)

### Mo–V refit

The published assessments give the bcc a mixing enthalpy of +4.8 to −3.7 kJ/mol at x = 0.5; DFT gives −9 to −10. The bcc gap below 1124 K reported by Yang et al. (2021)
is probably casting segregation: their own diffusion couple shows only 1–2 µm of mixing in 70 days, while the two regions are 50–100 µm wide. The refit (`build/mov_check/`) takes
the enthalpy from DFT and fits one bcc entropy term and two liquid terms to the solidus and liquidus of Rudy (1969).

| | Bratberg 2002 | Yang 2021 | refit |
|---|---|---|---|
| bcc L0 (J/mol) | +19245 | −14800 + 13.07 T (plus L1, L2) | −37600 + 21.02 T |
| ΔH_mix bcc, x = 0.5 (kJ/mol) | +4.8 | −3.7 | −9.4 |
| solidus / liquidus rms (K) | 20 / 21 | 17 / 14 | 12 / 12 |
| bcc gap closes at | 1157 K | 1124 K | no gap |

### V–W refit

Bratberg (2005) has a bcc mixing enthalpy of +4.5 kJ/mol at x = 0.5 and an unmeasured bcc gap below 1070 K; DFT gives −6.2. The refit (`build/vw_check/`) takes the enthalpy from DFT, one bcc entropy term
from the published melting range, and fits the liquid to the solidus of Rudy (1969).

| | Bratberg 2005 | refit |
|---|---|---|
| bcc L0 (J/mol) | +17828 | −24900 + 11.94 T |
| ΔH_mix bcc, x = 0.5 (kJ/mol) | +4.5 | −6.2 |
| solidus rms against Rudy (K) | 57 | 15 |
| bcc gap closes at | 1070 K | no gap |

### Ti–W: Spitaler & Romaner 2025 replaces Jonsson 1996

Both reproduce the measured bcc gap, solidus and liquidus about equally well. The new assessment also agrees with DFT and with the measured eutectoid (`build/tiw_check/`). It was made with third-generation unaries;
on the SGTE unaries used here it gives the same gap top and eutectoid as in the paper.

| | Jonsson 1996 | Spitaler & Romaner 2025 | reference |
|---|---|---|---|
| ΔH_mix bcc, x = 0.5 (kJ/mol, 1500 K) | +1.1 | −3.6 | DFT −4.1 (relative to real bcc Ti) |
| bcc gap closes at (°C) | 1218 | 1245 | about 1250 |
| eutectoid (K) | 1015–1020 | 985–990 | 973–998 |
| solidus rms against Rudy (K) | 23 | 29 | |
| mixing entropy at x = 0.5 / 0.75 W (J/mol/K, 1500 K) | 2.6 / 1.9 | 0.6 / −1.3 | not measured |

The 26 as-cast and ML alloys with Ti and W keep their class; their bcc solvus moves by −186 to +9 K. In the annealed benchmark the borderline CrNbTiW becomes a miss (0.89 → 0.88).

### Cr–Ti: Flores 2024 replaces Saunders 1998

The first RHEA9 took Cr–Ti from Saunders 1998 (LB), which has no C36 phase, although TiCr₂ is
C36 between about 1073–1493 K and 1543 K. All eight open Cr–Ti assessments were compared
(`build/crti_check/`):
- **Phase fields.** All eight give nearly the same bcc/Laves fields, Laves maximum (1620–1645 K;
  experiment 1643 K) and liquid/bcc minimum.
- **Energetics.** Saunders 1998 reaches that diagram with a Cr₂Ti formation enthalpy of only
  −0.6 kJ/mol-atom and a strongly repulsive bcc (G_ex = +4.8 kJ/mol-atom at x = 0.5,
  1273 K). The other assessments give −6.8 to −11.4 and +1.6 to +3.0. PBE (C15 Cr₂Ti,
  `build/laves_v/dft/`) gives −11.0.
- **Flores 2024.** Fitted to new DTA of the polytypes, Knudsen-cell bcc activities and DFT
  Laves enthalpies. It places C15→C36 at about 1420–1450 K on both sides of TiCr₂, instead
  of the older 1073/1493 K split.

Flores 2024 is adopted after harmonising its Laves endmembers (above).
- All 36 binaries are reproduced.
- The annealed benchmark (the 29 compiled entries) keeps accuracy 0.92 and 9/16 phase types. Ghosh 2002, which needs no
  harmonisation, gives 0.88: it loses the borderline CrNbTiW.
- The as-cast Cr+Ti alloys keep their class. Their solidus falls by 19–50 K.
- The solvus of the annealed Cr+Ti alloys moves by −65 to +30 K.

![Cr–Ti check](build/crti_check/fig_crti_check.png)

### RHEA9 limitations

The RHEA6 limitations apply. In addition:
- **Mo–Ta at high temperature rests on one thermochemical anchor.** The refit
  (`build/mota_refit/`) matches DFT and the bcc excess Gibbs energy at 1200 K, which comes
  from the agreement of three assessments rather than the EMF data themselves. No data
  constrain the bcc between 1300 K and the solidus; the small excess entropy assumed there
  is backed by DFT, not by measurement. Annealing data on Mo–Ta-containing RHEAs would test
  it.
- **The Mo–V entropy term is large and weakly supported.** It leaves only 0.5 of the 5.8 J/mol/K ideal mixing entropy at x = 0.5 and rests on the measured
  width of the freezing range (`build/mov_check/`). A smaller term would make the bcc 1–3 kJ/mol more stable at 1473 K.
- **The V–W bcc is uncertain by about ±2.5 kJ/mol** at x = 0.5 and 1473 K: the sign of its enthalpy comes from DFT, and the measured melting range does not fix the entropy term (`build/vw_check/`).
- **The Ti–W mixing entropy is very low, and negative in W-rich alloys** (−1.3 J/mol/K at 75 % W and 1500 K). This is doubtful. It follows from combining the DFT enthalpy with a bcc gap measured in one laboratory (`build/tiw_check/`).
- **Mo–Ti is a refit** (`build/timo_refit/`) to DFT and to calculated phase boundaries; the
  disputed bcc miscibility gap (Terauchi 1977) is not reproduced.
- **The 83 estimated Laves endmembers** decide how much of the elements without their own
  binary Laves phase (e.g. Nb in ZrW₂, Ti in HfV₂) a Laves phase can dissolve. They are set to
  be clearly unstable, so Laves solubilities and solvus temperatures in alloys where several
  Laves formers meet are probably underestimated.
- **Laves phases in V- and W-containing alloys are under-predicted** in annealed and sintered
  alloys (NbTiV2Zr, HfNbTiVZr, CrMoNbV, CrTaVW family): the C15 is 1–4 kJ/mol short (`build/laves_v/`,
  `build/vzr_ternary/`). Cr–Nb–V has a fitted ternary parameter (`build/crnbv_ternary/`), which does not agree with one published section at 1173 K.
  The as-cast "Laves" of HfNbTiVZr and of the two HfNbTaTiZr–W alloys were mislabelled in the
  source data (`validation/curation/`). The estimated endmembers alone cannot fix it. 0 K DFT of the C15 cells (`build/laves_v/dft/`) is off by about ±10 kJ/mol-atom on
  the assessed Laves phases and predicts false V₂Nb / V₂W Laves, so it cannot fix it either.
  Ternary phase data are needed.
- **Oxygen is not included.** It stabilises hcp in Ti-, Zr- and Hf-rich alloys, so contaminated samples can show hcp that RHEA9 does not predict
  (`build/hcp_nbtivzr/`).
- **HfNbTaTiZr:** the bcc + bcc split is predicted below 1208 K, but the alloy is single bcc at 1173 K. The rest of the error is within the uncertainty of the binary and
  ternary data. Take solvus temperatures in Hf–Nb–Ta–Ti–Zr as ±60–100 K (`build/hfnbtatizr_split/`).
- **Nb–V–Zr:** NbVZr comes out as 100%
  C14 Laves at 1373 K, where 72% Laves is measured (`build/vzr_ternary/`).
- **Al is not included in RHEA9.** Alloys with Al need `database/RHEA10-SGTE.tdb`, which is much less reliable
  (`build/al/`). For alloys without Al use RHEA9, not RHEA10: below about 880 K RHEA10 gives a false compound without Al in Nb–Ti, also in alloys with up to 3 at.% Al. The app and `calphad_screen.py` report it.

## Usage

```bash
pip install -r requirements.txt

# rebuild the databases (optional; they are committed)
python build/build_tdb.py build/sgte_sources database/RHEA6-SGTE.tdb
python validation/check_binaries.py database/RHEA6-SGTE.tdb build/sgte_sources validation/binary_reproduction.csv
python build/harmonise_laves.py build/sgte_sources build/harmonised
python build/build_rhea9.py build/sgte_sources build/harmonised database/RHEA9-SGTE.tdb
python validation/check_binaries9.py database/RHEA9-SGTE.tdb build/sgte_sources build/harmonised validation/binary_reproduction9.csv
python build/al/build_rhea10.py database/RHEA9-SGTE.tdb build/al/sgte_sources database/RHEA10-SGTE.tdb
python build/check_rebuild.py        # builds all three in a temporary folder and compares them with database/

# screen compositions (one column per element, at.% or mole fraction; the elements of the
# chosen database are used, rows with other elements are skipped)
python calphad_screen.py data/pareto_updated.xlsx results/calphad_screening_1000.csv --workers 4 \
    --first pareto_3obj,pareto_2obj
python analyse_screening.py results/calphad_screening_1000.csv results/
python make_figures.py results/calphad_screening_ranked.csv results/
```

The 1000-alloy screen (RHEA6) takes about an hour on 4 cores and is resumable after an
interruption. Use `--tdb database/RHEA9-SGTE.tdb` for alloys with Cr, V or W; each alloy is
calculated in its own element system, and alloys with W are scanned up to 3800 K.
The results in `results/` were produced with RHEA6 and the version of `calphad_screen.py`
in commit af8f973, which padded absent elements to 10⁻⁶ instead of leaving them out.
For the six equiatomic alloys this changed one solvus, by 12 K.
Re-run flagged alloys with `--pdens 2000`, which is slower but samples more densely.
In Python:

```python
from pycalphad import Database, equilibrium, variables as v
db = Database("database/RHEA6-SGTE.tdb")
eq = equilibrium(db, ["HF", "MO", "NB", "TA", "TI", "ZR", "VA"], list(db.phases),
                 {v.X("MO"): 0.2, v.X("NB"): 0.2, v.X("TA"): 0.2, v.X("TI"): 0.2,
                  v.T: 1473, v.P: 101325, v.N: 1}, calc_opts={"pdens": 2000})
```

For a single calculation, check the result with a second sampling density, or use
`calphad_screen.py`, because of the miscibility-gap issue described above.
