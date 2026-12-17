# RHEA9 bcc binaries vs the ML_RHEAs SQS energies

`compare_sqs.py` compares the bcc mixing enthalpy of a TDB with the 252 SQS DFT cells of
[ML_RHEAs](https://github.com/kAbdleghafar/ML_RHEAs) (branch `revision`,
`data/C44_extended_2NN_network_descriptors.csv`, column `E_total_eV_per_atom`). The cells
span Hf–Mo–Nb–Ta–Ti–Zr and were computed with Quantum ESPRESSO (PBEsol, PAW, 55/550 Ry,
32–40 atoms, k-mesh 4×4×2, relaxed). There are 22 binary, 101 ternary, 99 quaternary and
30 quinary/senary cells, and every pair appears in 44–128 of them. The DFT data are
not copied here; the outputs hold derived mixing enthalpies only.

    python build/dft_sqs/compare_sqs.py ML_RHEAs/data/C44_extended_2NN_network_descriptors.csv \
        database/RHEA9-SGTE.tdb OUT_DIR [--pure ML_RHEAs/data/pure_elements.csv]

## Method

The difference E_DFT − ΔH_mix,CALPHAD (BCC_A2 at 300 K, relative to the bcc elements) is
fitted with element terms plus one regular interaction per pair. The result, dW_ij, is the
change of the regular interaction that DFT asks for; dW/4 is the change of ΔH_mix at
x = 0.5. Positive dW means DFT is more repulsive than the database.

**The bcc element references are the main uncertainty.** Two choices are run:

- `free_refs/`: the bcc element energies are fitted together with the pairs (fit residual
  0.42 kJ/mol).
- `fixed_refs/`: the bcc energies of Hf, Mo, Ti and Zr are taken from ML_RHEAs
  `data/pure_elements.csv`, which uses the same settings but one-atom cells with a 20×20×20
  k-mesh (fit residual 0.80 kJ/mol).

The fitted references are 5–12 kJ/mol below the computed ones (Hf −11.7, Zr −7.5, Mo −6.6,
Ti −5.5). Hf and Zr never exceed 50 at.% in the SQS set, so the extrapolation to the pure
elements is weak, and the pair interactions change with the choice. Two SQS cells of the
same alloy differ by up to 1.5 kJ/mol in energy (Alloy_26, 98, 150; `data/sqs_scatter`).

## Result (`verdict.csv`)

"Robust" means the same sign and more than 2 standard errors under both reference choices.

| pair | ΔH_mix(x=0.5) change DFT asks of RHEA9 (kJ/mol) | verdict | Marker 2018 (PBE) |
|---|---|---|---|
| Mo–Ti | −7.4 to −11.7 | RHEA9 too repulsive | agrees (RHEA9 too repulsive by about 7) |
| Mo–Ta (Turchi) | +8.2 to +9.7 | RHEA9 too attractive | disagrees: Marker is close to Turchi |
| Mo–Ta (Kaufman) | −3.5 to −8.4 | RHEA9 too repulsive | agrees |
| Mo–Nb | +3.6 to +4.3 | RHEA9 too attractive | disagrees: Marker W −41 vs −16 to −18 here |
| Mo–Zr | +3.6 to +4.1 | RHEA9 too attractive | disagrees: Marker matches RHEA9 |
| Nb–Zr | +4.6 to +5.0 | RHEA9 too attractive | disagrees: Marker less repulsive than RHEA9 |
| Nb–Ta | about 0 | agrees | agrees |
| Hf–Mo, Hf–Nb, Hf–Ta, Hf–Ti, Hf–Zr | sign depends on references | undetermined | no Hf data |
| Nb–Ti, Ta–Ti, Ta–Zr, Ti–Zr | sign depends on references | undetermined | — |

What holds for both DFT sets and both reference choices:

1. **Ti–Mo (Saunders 1998) is too repulsive in bcc by roughly 7–12 kJ/mol at x = 0.5.** This
   is the clearest binary error in RHEA9.
2. **Mo–Ta lies between the two assessments.** W(DFT) is −32 to −54 kJ/mol here and −63 in
   Marker. Kaufman 1991 (W ≈ −19) is too weak in both DFT sets. Turchi 2005 (ΔH ≈ −19 kJ/mol
   at x = 0.5) is close to Marker but 8–10 kJ/mol too negative for these SQS. The 300–700 K rise
   of the BCC solvus after the Mo–Ta switch (`validation/mota_switch/`) is therefore probably an
   upper bound.
3. **Nb–Ta is right.**

The Hf pairs, which matter most for the as-cast failures, cannot be pinned down with these
data. Doing so would need either cells richer in Hf (and Zr) or bcc references computed in
the SQS supercell with the same k-mesh. Run one bcc Mo cell and one bcc Hf cell in the
32-atom SQS geometry with the 4×4×2 mesh. Whether their energies match `pure_elements.csv`
or the fitted values decides between the two columns above.

The Mo–Nb, Mo–Zr and Nb–Zr signals in these data conflict with Marker et al. (2018).
Neither DFT set alone is enough to change those binaries.
