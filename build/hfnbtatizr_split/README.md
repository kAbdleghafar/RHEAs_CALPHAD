# Why RHEA9 splits HfNbTaTiZr into two bcc phases at 1173 K

Protected from oxygen, HfNbTaTiZr is single bcc after 1000 h at 1173 K (Poulain et al., Acta Mater. 280 (2024) 120295). RHEA9 gives bcc + bcc
below 1288 K. This folder looks for the binary or ternary responsible.

**Result: no single culprit, and RHEA9 is unchanged.** Five repulsive pairs add up to the split. The measured ternaries that
contain them agree with RHEA9 within their scatter. Everything the existing data allow lowers the solvus to about 1205 K, not 1173 K. The rest must lie in ternaries that contain Hf,
for which I found no measured phase equilibria.

## 1. The error is real, but small in energy

- The RHEA9 **spinodal is at 1257 K**. At 1173 K the alloy would separate without a nucleation barrier, so slow nucleation cannot explain the single bcc.
- The driving force at 1173 K is only **185 J/mol**. The solvus is very sensitive: an uncertainty of ±2 kJ/mol on every binary bcc L0 gives ±61 K, and ±3 kJ/mol gives ±91 K
  (`combine.py` → `combine.txt`).
- **It is not specific to RHEA9.** The independent database of Gao et al. (CMC 85 (2025), doi 10.32604/cmc.2025.067266) puts the solvus at 1303 K.

## 2. Which pair drives it (`sensitivity.py` → `sensitivity.csv`)

| pair | bcc L0 at 1173 K (kJ/mol) | solvus without the pair (K) | change per −1 kJ/mol (K) | L0 change needed for 1173 K (kJ/mol) |
|---|---|---|---|---|
| Ta–Zr | 32.6 | 969 | −14.0 | −10 |
| Hf–Ta | 22.9 | 1055 | −13.0 | −10 |
| Nb–Zr | 19.8 | 1123 | −10.5 | −13 |
| Hf–Nb | 22.7 | 1124 | −9.8 | −15 |
| Ta–Ti | 12.0 | 1215 | −7.1 | not reached |

Making Nb–Ta more repulsive (+9) or Hf–Zr more repulsive (+13) would also do it, but both pairs mix almost ideally. No pair can move by 10 kJ/mol: see below and `../hfzr_check/`.

## 3. What the measurements allow

| system | data | RHEA9 | room left | solvus with it (K) |
|---|---|---|---|---|
| **Ta–Zr, Ta–Ti–Zr** | Hoch & Butrymowicz 1964: 5 boundary points at 1273 K, 3 alloys at 1773 K | 3/3 at 1773 K; boundary off by −1.3 at.% Zr on average, 3.6 rms | about −5 to +10 kJ/mol; −10 already fails one 1773 K alloy | 1277 |
| **Nb–Zr, Nb–Ti–Zr** | 973 K section, US patent 6,238,491, Fig. 7b | gap edge 44 K too high on average if the axes are at.%, 5 K too low if wt.% | −20 (at.%) or 0 (wt.%) | 1258 or 1290 |
| **Hf–Ta** | disputed: Okamoto 1996 draws a gap (monotectoid 1356 K); Carpenter et al. 1971 say the system is β-isomorphous | gap up to 1443 K, stable above about 1350 K | −3 removes the stable gap, but lowers the hcp boundary by 60–80 K | 1252 |
| all three at their limits | | | | **1205** |

(`tatizr.py`, `nbtizr.py`, `hfta_test.py`, `combine.py`.)

- **Ta–Zr, the strongest pair, is cleared.** RHEA9 reproduces its gap inside Ta–Ti–Zr without a ternary parameter.
- **Hf–Ta alone cannot be the cause.** Even without a stable gap, the alloy still splits below 1252 K.

## 4. What is left: the six Hf ternaries

- A common L0 of about −17 kJ/mol in all six would bring the solvus to 1173 K, or about −5 on top of the three limits above. That is under 0.7 kJ/mol at a ternary's equiatomic point.
- **DFT does not support this sign** (`dft_hf_ternaries.py`). The ML_RHEAs cells give +19 ± 10 kJ/mol, or +103 ± 35 when the binaries get a second term. The value is not robust, there
  are no Hf–Nb–Ta, Hf–Nb–Zr or Hf–Ta–Zr cells, and five of the ten binaries have none.
- **Not modelled:** short-range order, which would stabilise the single phase and is absent from the CALPHAD bcc model. It is a possible cause, not a tested one.

## Decision

- **No parameter is added.** Fitting the Hf ternaries to HfNbTaTiZr would turn the only clean test into fit data, and would hide any error in the binaries.
- **Hf–Ta stays as published** until the original papers are read. Only the abstract of Carpenter et al. was available.
- **Use for the paper:** quote bcc + bcc solvus temperatures of Hf–Nb–Ta–Ti–Zr alloys with about ±100 K.

## What would settle it

1. Full texts on Hf–Ta: Carpenter, Liu & Mardon, Metall. Trans. 2 (1971) 125 (doi 10.1007/BF02662647); Krug, Oden & Romans, Metall. Trans. A 6 (1975) 997.
2. Tie-lines in Hf–Nb–Ta, Hf–Ta–Zr or Hf–Ta–Ti at 1173–1473 K, from oxygen-protected anneals. RHEA9 predicts bcc + bcc in HfNbTaZr up to 1512 K and in HfTaTiZr up to 1332 K, so
   a protected anneal of either at 1273 K is a strong test.

## Limits

- The Hoch & Butrymowicz points were read off Fig. 6 of Gao et al. (about ±0.5 at.%), not from the original paper.
- The Nb–Ti–Zr section is a patent drawing. Its axis unit is not stated, and the binary edges do not decide between at.% and wt.%.
- `bcc.py` is a fast bcc-only model (solvus 1290 K, pycalphad 1288 K). It leaves out hcp.
- NbTaTiZr after 2 h at 1473 K (Metals 12 (2022) 394) is still dendritic, so it is not used as equilibrium data.
