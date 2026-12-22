# Why RHEA9 misses the V- and W-Laves phases

Follow-up to the annealed benchmark (`../../validation/annealed/`): NbTiV2Zr (1473 K) and HfNbTiVZr
(1173 K) form a Laves phase, and so do the sintered CrTaVW alloys (1773 K). RHEA9 does not.

The compilation gave 1073 K for HfNbTiVZr. The paper (Fazakas et al. 2014) anneals for 600 s at
573, 773, 973 and 1173 K, and the HfV₂ Laves appears only at 1173 K. The calculations below
were made at 1073 K, except the 1173 K row of the table in section 2. At 1173 K the shortfall is
1.0 kJ/mol larger, so the conclusions hold with a larger margin. The as-cast "Laves" of HfNbTiVZr
in the MPEA dataset is an unknown metastable phase (`../../validation/curation/`).

## 1. The binaries are right (`v_laves_df.py`)

| compound | RHEA9: C15 disappears at | measured |
|---|---|---|
| ZrV₂ | 1573–1598 K | peritectic about 1573 K (1300 °C) |
| HfV₂ | 1798–1823 K | peritectic about 1823 K (1550 °C) |

The Cr–Ta (Cr₂Ta) and Ta–V (V₂Ta) Laves phases come from their SGTE assessments unchanged
(`crtavw_df.py`).

## 2. In the alloys the Laves is short by a few kJ/mol

The C15 driving force (positive means C15 should form) is the minimum over C15 compositions of
G − Σ μᵢxᵢ, with μ from the equilibrium without C15.

| alloy, T | C15 driving force | most favourable C15 |
|---|---|---|
| NbTiVZr, 1073 K (no V-rich Laves, see below) | −3.9 kJ/mol | V 0.65, Zr 0.33, Nb 0.02 |
| NbTiVZr, 1273 K (no V-rich Laves, see below) | −5.8 kJ/mol | V 0.66, Zr 0.32, Nb 0.02 |
| NbTiVZr, 1473 K (single bcc after 24 h) | −7.4 kJ/mol | V 0.58, Zr 0.29, Nb 0.07, Ti 0.05 |
| NbTiV2Zr, 1473 K | −5.0 kJ/mol | V 0.65, Zr 0.32, Nb 0.03 |
| HfNbTiVZr, 1073 K | −1.8 kJ/mol | V 0.67, Hf 0.21, Zr 0.13 |
| HfNbTiVZr, 1173 K (the paper's temperature) | −2.8 kJ/mol | V 0.67, Hf 0.20, Zr 0.13 |
| CrNbTiVZr, 1473 K (Laves observed and predicted) | +1.9 kJ/mol | Cr 0.59, Zr 0.29, V 0.08, Nb 0.04 |
| CrTaVW, 1273 / 1473 / 1773 K | −0.5 / −1.4 / −3.3 kJ/mol | (Cr,V)₂Ta |
| Cr24Ta24Ti4V24W24, 1773 K | −4.1 kJ/mol | (Cr,V)₂Ta |

**NbTiVZr is not evidence for the V-Laves gap.** Yurchenko et al. (Metals 6 (2016) 298) find three
phases after 100 h at 1073 and 1273 K: a Nb–V-rich bcc (46 vol.%), a Zr-rich hcp (35–37 %) and a phase
they call C15 Laves (17–19 %). The measured composition of that phase is Ti77Nb9V9Zr5 at 1273 K and
Ti56Zr36Nb5V3 at 1073 K. A ZrV₂-type Laves phase needs about 67 % V, so it is not one. It may be a
Ti-rich fcc phase stabilised by O, N or C, but the paper does not report these elements. An earlier
version of this page took the abstract's "C15" at face value and derived a limit of 5.8–7.4 kJ/mol
from it. That limit is withdrawn.

**What NbTiVZr does show is a bcc-side error** (`nbtivzr_phases.py`). RHEA9 keeps it single bcc down to
723 K, while the alloy separates into Nb–V-rich and Zr-rich phases. The distance of each measured
composition above the RHEA9 equilibrium, taken as bcc:

| T | Nb–V-rich matrix | Zr-rich phase | Ti-rich phase | C15 (most favourable composition) |
|---|---|---|---|---|
| 1273 K | 1.7 kJ/mol | 2.9 | 6.3 | 5.8 |
| 1073 K | 1.0 kJ/mol | 2.0 | 2.2 | 3.9 |

- The bcc demixing is short by only 1–3 kJ/mol, less than the Laves phase.
- As hcp the Zr-rich phase is 4.3–4.9 kJ/mol short. At 1273 K it is above the transus of pure Zr
  (1136 K), so it was either bcc at temperature and transformed on air cooling, or is stabilised by
  oxygen or nitrogen.
- Possible contamination makes this an indication, not a fitting target.

The favourable C15 is essentially ZrV₂/HfV₂ or (Cr,V)₂Ta. In RHEA9 it can barely dissolve Nb, Ti
or W, because those endmembers are the estimated +60 kJ/mol-formula values.

## 3. The estimated endmembers alone cannot fix it (`sensitivity.py` → `sensitivity.csv`)

G(C15,V:NB) and G(C15,V:TI) were set to E + 2 GHSER_V + GHSER_X:

| E (J/mol-formula) | C15 in binary V–Nb / V–Ti (must be none) | NbTiV2Zr 1473 K | HfNbTiVZr 1073 K |
|---|---|---|---|
| +60000 (RHEA9) | none | BCC | BCC |
| +30000, +15000 | none | BCC | BCC |
| 0 | none | BCC | BCC |
| −15000 | **C15 in both binaries** | BCC + 23% C15 | BCC + 22% C15 |
| −30000 | C15 in both binaries | BCC + 64% C15 | BCC + 32% C15 |

Laves appears in the alloys only once V₂Nb and V₂Ti become stable in their own binaries. Neither
binary has a Laves phase, so that is not allowed. The missing stability is therefore ternary,
not an endmember problem. Two descriptions could supply it, and the data cannot yet tell them apart:
- **Laves-side:** mixing interactions on the large-atom site, such as L(C15,V:NB,ZR) or L(C15,V:HF,NB).
- **bcc-side:** positive bcc ternaries in Nb–V–Zr, Ti–V–Zr or Hf–Nb–V. The NbTiVZr data above point this way, but annealed NbVZr
  points to the Laves side: RHEA9 lacked its C14 phase (`../vzr_ternary/`). Both were found to be needed.

Either needs ternary phase data, such as the Laves composition and phase fractions in annealed
Nb–V–Zr / Ti–V–Zr alloys, or new DFT. The ML_RHEAs SQS set has no V.

For the CrTaVW alloys the analogous question is the solubility of W in (Cr,V)₂Ta. The Cr:W and
V:W endmembers are also +60 kJ/mol estimates, which is TASKS.md item 4.

## 4. DFT for the Laves endmembers and site mixing (`dft/`, `apply_dft.py`, `apply_W/`)

- 0 K PBE C15 energies for 22 cells: the assessed compounds, the estimated endmembers, and mixed-site cells.
- **Calibration fails.** On the assessed compounds PBE is off by ±9–11 kJ/mol-atom in both directions: ZrV₂ and HfV₂ come out unstable, while TaV₂, Cr₂Ti and ZrW₂ are overbound.
- **False Laves phases.** PBE puts a V₂Nb Laves at least 11.6 kJ/mol-atom below the bcc solid solution, and the raw V₂W energy makes Laves stable in binary V–W. Neither system has a Laves phase.
- **Below DFT resolution.** The 2–7 kJ/mol the alloys need is smaller than the DFT error, so no DFT Laves parameter is adopted.
- **Indicative:** Zr–Nb and Zr–Ti mixing on the Laves large site is repulsive (+6 to +7 kJ/mol-formula), so the Laves is unlikely to dissolve Nb or Ti alongside Zr. Details in `dft/README.md`.

## Decision

- RHEA9 is not changed. A fix would mean adding ternary parameters fitted to compiled, partly ambiguous labels: "Sec.", unknown anneal times, possible cooling products.
- Next steps (TASKS.md items 3 and 4):
  - measured Laves compositions in NbTiV2Zr / HfNbTiVZr (Senkov 2013; Fazakas 2014);
  - Nb–V–Zr and Ti–V–Zr ternary isothermal sections: **done since**, and RHEA9 was changed (`../vzr_ternary/`). The numbers in this
    file are for the database before that change. Now C15 is 1.9 kJ/mol short in NbTiV2Zr and 1.4 in HfNbTiVZr (1.5 after the Hf–Nb change, `../hfnbtatizr_split/`).
- The C15 DFT has been done (section 4). It cannot decide the question.

## Files

- `v_laves_df.py`: C15 driving forces in the V alloys; ZrV₂ / HfV₂ stability limits.
- `nbtivzr_phases.py`: the measured phases of NbTiVZr (Yurchenko 2016) against RHEA9.
- `crtavw_df.py`: C15 driving force in the CrTaVW alloys and in Cr₂Ta / V₂Ta.
- `sensitivity.py sensitivity.csv`: the V:Nb / V:Ti endmember scan.
- `dft/`: C15 and reference DFT (see `dft/README.md`); `apply_dft.py` → `apply_W/checks.csv`, `apply_W/parameters.csv`.
