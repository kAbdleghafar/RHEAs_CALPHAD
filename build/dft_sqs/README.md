# RHEA9 bcc binaries vs the ML_RHEAs SQS energies

Source of the DFT data: K. A. Abdelghafar, H. A. Aly, A. S. Hakeem, K. A. Askar, *DFT insights and physics-constrained machine learning for the elastic constants of BCC refractory high-entropy alloys*, Materialia (2026) 102987, doi:10.1016/j.mtla.2026.102987; data: doi:10.5281/zenodo.25570724.

`compare_sqs.py` compares the bcc mixing enthalpy of a TDB with the 252 SQS DFT cells of
[ML_RHEAs](https://github.com/kAbdleghafar/ML_RHEAs) (branch `revision`,
`data/C44_extended_2NN_network_descriptors.csv`, column `E_total_eV_per_atom`). The cells
span Hf–Mo–Nb–Ta–Ti–Zr and were computed with Quantum ESPRESSO (PBEsol, PSlibrary 1.0.0
PAW, 55/550 Ry, Gaussian smearing 0.009 Ry, 32–40 atoms, relaxed). There are 22 binary,
101 ternary, 99 quaternary and 30 quinary/senary cells, and every pair appears in 44–128
of them. The DFT data are not copied here; the outputs hold derived mixing enthalpies only.

> The tables below are for RHEA9 **before the Mo–Ti and Mo–Ta refits** (Saunders 1998 Mo–Ti,
> Turchi 2005 Mo–Ta). After the Mo–Ti refit (`../timo_refit/`) the Mo–Ti dW is +0.8 ± 1.0
> kJ/mol (was −32.5); after the Mo–Ta refit (`../mota_refit/`) the Mo–Ta dW is +2.2 ± 0.7
> (was +33.4), and the overall rms is 2.73 kJ/mol (was 4.07). See `../mota_refit/dft_sqs_after/`.

    python build/dft_sqs/compare_sqs.py ML_RHEAs/data/C44_extended_2NN_network_descriptors.csv \
        database/RHEA9-SGTE.tdb OUT_DIR \
        --pure ML_RHEAs/data/pure_elements.csv --pure build/dft_sqs/kmesh_test/pure_elements_NbTa.csv \
        --fix Mo,Nb,Ta

## Method

The difference E_DFT − ΔH_mix,CALPHAD (BCC_A2 at 300 K, relative to the bcc elements) is
fitted with element terms plus one regular interaction per pair. The result, dW_ij, is the
change in pair i–j's regular interaction that DFT asks for. dW/4 is the change in ΔH_mix at
x = 0.5; positive means DFT is more repulsive than the database.

### Element references

The bcc element energies fitted from the alloys alone are 5–12 kJ/mol below the computed
one-atom energies in ML_RHEAs `data/pure_elements.csv` (Hf −11.7, Zr −7.5, Mo −6.6,
Ti −5.5). The SQS cells and the references use different k-point densities, so this was
tested (`kmesh_test/`, QE 7.6 from conda-forge, the same pseudopotentials):

- the one-atom references were reproduced to within 0.03 kJ/mol (Mo, `dft_references.py`
  itself) and 0.6–1.0 kJ/mol (Hf, Ti, Zr, run at the stored lattice parameter, without
  relaxation);
- the meshes of the SQS cells are equivalent by zone folding to 8×8×8 (32 atoms), 8×8×10 (40)
  and 12×12×10 (36) for a 2-atom cubic cell. They change the element energies by at most
  +1.2 kJ/mol (Mo, 8×8×8) and by less than 0.3 kJ/mol for Hf, Ti and Zr.

**The k-mesh does not explain the gap.** The computed references are good ideal-bcc
energies. The gap comes from the regular-solution form: mixing relative to ideal bcc is not
regular near the pure elements, above all for Ti, Zr and Hf, whose ideal bcc is mechanically
unstable and relaxes locally in the alloys. bcc Nb and Ta were computed here with
`dft_references.py` (`kmesh_test/pure_elements_NbTa.csv`).

Three reference choices were fitted:

| choice | fixed | fit residual | use |
|---|---|---|---|
| `stable_refs/` (**main**) | Mo, Nb, Ta at the computed energies | 0.69 kJ/mol | stable bcc elements are well defined in both DFT and CALPHAD. The bcc of Ti, Zr and Hf is an effective state in CALPHAD (SGTE lattice stabilities), so their terms are fitted. |
| `free_refs/` | none | 0.42 kJ/mol | sensitivity check |
| `all_refs/` | all six | 0.90 kJ/mol | forces ideal bcc Ti/Zr/Hf as the reference, which CALPHAD's bcc is not; shown for completeness |

The SQS scatter is up to 1.5 kJ/mol between two cells of the same alloy (Alloy_26, 98,
150; `data/sqs_scatter`).

## Result (`verdict.csv`, `stable_refs/`)

| pair | ΔH_mix change at x = 0.5 DFT asks of RHEA9 (kJ/mol) | DFT relative to RHEA9 | Marker 2018 (PBE) |
|---|---|---|---|
| Mo–Ti | −8.1 ± 0.3 | more attractive | agrees |
| Mo–Ta (Turchi) | +8.4 ± 0.1 | less attractive | Marker is close to Turchi |
| Mo–Ta (Kaufman) | −5.9 ± 0.2 | more attractive | agrees |
| Hf–Mo | +5.2 ± 0.7 | more repulsive | no Hf data |
| Nb–Zr | +4.9 ± 0.8 | more repulsive | Marker less repulsive |
| Ti–Zr | +4.6 ± 0.9 | more repulsive | Marker more attractive |
| Hf–Ta | +4.3 ± 0.8 | more repulsive | no Hf data |
| Mo–Zr | +3.7 ± 0.7 | more repulsive | Marker in between |
| Ta–Zr | +3.4 ± 0.8 | more repulsive | Marker less repulsive |
| Mo–Nb | +3.0 ± 0.6 | more repulsive | Marker close to RHEA9 |
| Hf–Ti | +2.2 ± 0.7 | slightly more repulsive | no Hf data |
| Nb–Ti | −1.6 ± 0.3 | slightly more attractive | Marker more repulsive |
| Ta–Ti | +0.6 ± 0.2 | about equal | Marker less repulsive (W 1 vs 12) |
| Nb–Ta, Hf–Nb, Hf–Zr | < 1 | agrees | agrees (Nb–Ta) |

All pairs that differ from RHEA9 keep their sign when the references are fitted freely. With
ideal bcc Ti/Zr/Hf forced as the reference (`all_refs/`), the pairs involving those elements
change sign, for the reason given above.

## Reading

1. **Ti–Mo (Saunders 1998) is too repulsive in bcc by about 8 kJ/mol at x = 0.5.** Both DFT
   sets agree. It is the clearest binary error in RHEA9.
2. **Mo–Ta: DFT gives −10.9 kJ/mol at x = 0.5**, between Kaufman 1991 (−5) and Turchi 2005
   (−19). Marker's PBE value (−15.6) is closer to Turchi. (Now refitted, `../mota_refit/`.)
   The 300–700 K rise of the BCC solvus after the Mo–Ta switch (`validation/mota_switch/`)
   is therefore probably an upper bound.
3. **The pairs that link Hf/Zr with Mo/Nb/Ta come out *more* repulsive in DFT than in
   RHEA9** (by 3–5 kJ/mol). This is the opposite of the hypothesis that they are too
   repulsive, and it would strengthen the Hf–Zr-rich / refractory-rich bcc splits, not
   weaken them. Checked against the phase diagrams in `../hfzr_check/`: the shift contradicts
   them, and the signal changes sign with the bcc Hf/Zr/Ti references. All kept.
4. These are 0 K enthalpies of relaxed SQS cells. CALPHAD L parameters also carry excess
   entropy and were fitted to phase diagrams, and the two DFT sets (PBEsol here, PBE in
   Marker) disagree on Mo–Nb, Nb–Zr and Ti–Zr by more than their scatter. **No binary is
   changed on this basis alone.** A change must also keep the binary phase diagram:
   "DFT proposes, phase equilibria decide." Ti–Mo has since been refitted that way
   (`../timo_refit/`).

## `kmesh_test/`

- `run_kmesh.py`: the zone-folding test.
- `kmesh_results.csv`: the energies per element and mesh.
- `pure_elements_NbTa.csv`: bcc Mo (check), Nb and Ta from ML_RHEAs `dft_references.py`.
- `inputs/`: all pw.x inputs.

In `dft_references.py`, the `final_alat_bohr` column records the starting lattice parameter
(the header value of the vc-relax output). The energies are the relaxed ones.
