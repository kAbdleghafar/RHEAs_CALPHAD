# Ti–Nb–Ta: bcc ternary checked on the RHEA9 binaries

**Result: no Ti–Nb–Ta ternary is adopted.** Marker et al.'s parameter (Muggianu, v_Nb·L0 + v_Ta·L1
with L0 = −136 603.3 and L1 = −136 602.7) moves from *candidate* to **rejected**. This also
explains why the HfNbTaTiZr bcc solvus rose to 1530 K with it, which had been an open
question. RHEA9 is unchanged.

The same procedure as `../tmt_fit/` was used: DFT proposes a value; the phase equilibria decide.

![fit](fig_tnt_fit.png)

## Why Marker's parameter fails on RHEA9

Panel (c) of the figure shows the cause. **Marker's parameter opens a bcc miscibility gap inside
Ti–Nb–Ta at 1073–1273 K** (139 grid points at 1073 K, 27 at 1273 K). The gap lies between a
Ti-rich bcc (x_Ti ≈ 0.8) and a bcc of about Nb 0.3, Ta 0.2, Ti 0.5. Ti–Nb–Ta is a continuous
β (bcc) solid solution at these temperatures: all three binaries are isomorphous there.

The gap comes from the composition dependence of the term:
- the Muggianu form gives an excess of −136.6 kJ/mol × (1 − v_Ti);
- this is strongly negative on the Nb/Ta-rich side and vanishes towards Ti;
- that pushes Ti out of the Nb–Ta-rich bcc.

In HfNbTaTiZr this becomes the Nb–Ta-rich / Hf–Zr–Ti-rich bcc split, which raises the solvus
from 1288 K to 1530 K. The alloy is single bcc after 24–48 h at 1473 K, so the parameter
contradicts experiment.

RHEA9 uses exactly Marker's three binaries (Nb–Ti Zhang 2001, Ta–Ti Saunders 1998, Nb–Ta Xiong
2004). Under the standard Muggianu convention, which pycalphad and Thermo-Calc share, their own
description should therefore have this gap too. Their 673 and 823 K sections would not show it.
The gap is confirmed independently of the equilibrium solver: along the 1073 K tie-line the bcc
Gibbs energy lies 32 J/mol above the chord.

**Reading the two nearly equal terms as one constant −136.6 kJ/mol does not rescue it.** That
reading opens no gap, but it raises the HfNbTaTiZr solvus to 1552 K and moves the 823 K boundary
further from the data (rms 0.21, against 0.10 without a ternary). Either way, the parameter
fails on these binaries.

## Evidence for any other value

### DFT (`dft_ternary.py`, `dft_vs_rhea9.py` → `dft/`)

The method is the same as for Ti–Mo–Ta: each DFT set is fitted with its own binaries, a fitted
Ti reference, fixed bcc Nb and Ta, and one ternary term T.

| DFT set | points (ternary) | T, own binaries (kJ/mol) | T, RHEA9 binaries as they are |
|---|---|---|---|
| ML_RHEAs SQS, PBEsol | 17 (6) | **+10.8 ± 10.7** (with L2 on Ti–Nb: −8.9 ± 7.7) | −5.8 ± 14.3 |
| Marker 2018 SQS, PBE | 13 (3) | −51.7 ± 35.9 (with L2 on Ti–Nb: −68.1 ± 11.3) | −80.7 ± 32.3 |
| joint | 30 (9) | −47.2 ± 20.5 (dominated by Marker) | |

- `../ternary/candidates_report.md` shows RHEA9 3 kJ/mol above Marker's DFT at their three points (mean |error| 2.64 kJ/mol, before any ternary). That comparison holds bcc Ti at the SGTE lattice stability relative to hcp Ti. Most of the offset is in that reference, which `dft_vs_rhea9.py` fits; there the ML_RHEAs ternary cells are matched to 0.36 kJ/mol rms without a ternary.
- **ML_RHEAs gives no ternary excess.** It fits with an rms of 0.06 kJ/mol, and every cell's excess is under 0.21 kJ/mol (`dft/implied_ternary.csv`).
- **Marker gives −1.3 to −1.9 kJ/mol** per cell.
- **The two sets disagree in sign and size, and most of the disagreement is one bad binary energy** (`dft_relax/`). Marker's Ti0.5Nb0.5 SQS is 4.0–4.5 kJ/mol too high: our PBE recalculation (their functional and cell size, all three of their relaxation schemes) gives 4.0–4.6 kJ/mol relative to hcp Ti, against their 8.54. With that point corrected, Marker's ternary becomes −20 ± 7 kJ/mol (−19 ± 7 with L2), within 1–2σ of ML_RHEAs (+11 ± 11, or −9 ± 8 with L2). Both then say |T| ≲ 20 kJ/mol, i.e. under 0.75 kJ/mol at the equiatomic composition.

### Phase equilibria (`scan.py`, `fine_823K.py` → `scan/`)

**Data.** Na & Warnes (IEEE Trans. Appl. Supercond. 11 (2001) 3800) measured bcc / (bcc + hcp)
boundary points by XRD. There are three points at 823 K, read off Marker et al.'s Fig. 11b
(`na2001_823K.csv`; reading uncertainty about ±0.003). Their 673 K points are not used: the
authors considered those alloys not equilibrated.

**Residual.** For each point, the boundary is found along the ray from Ti through the point,
and the residual is s_model − s_data (s = 1 − x_Ti):

| bcc L0 (kJ/mol) | 823 K boundary: mean / rms ds | bcc gap points at 823 / 1073 / 1273 K | HfNbTaTiZr bcc solvus (K) |
|---|---|---|---|
| Marker form | −0.04 / 0.08 | 0 / **139** / **27** | **1530** |
| −136.6 (constant reading of Marker) | −0.19 / 0.21 | 0 / 0 / 0 | **1552** |
| −100 | −0.19 / 0.20 | 0 / 0 / 0 | – |
| −50 | −0.18 / 0.19 | 0 / 0 / 0 | 1311 |
| **0 (binaries only)** | −0.08 / 0.10 | 0 / 0 / 0 | **1288** |
| +5 | −0.03 / 0.07 | – | – |
| +10 | +0.03 / 0.08 | – | – |
| +20 | +0.14 / 0.16 | 0 / 0 / 0 | 1305 |
| +40 | +0.24 / 0.25 | 0 / **139** / 0 | – |
| +100 | +0.30 / 0.30 | 219 / 638 / 532 | **1536** |

- **The 823 K points prefer about +5 to +10 kJ/mol, but they cannot pin it down.**
  - Points 1 and 3 stay 0.17 apart in s at every L0; points 2 and 3 lie on almost the same ray, yet their boundaries differ by 0.085.
  - The best fit leaves rms 0.075, against 0.10 with no ternary.
  - The boundary is extremely temperature-sensitive near 823 K. On RHEA9 the Ti–Nb β boundary moves from x_Nb = 0.79 at 773 K to 0.63 at 823 K and below 0.40 at 848 K. A 20–30 K error in the low-temperature Ti–Nb or Ti–Ta β boundary would produce the same shift as the ternary. A ternary fitted to these points could therefore be compensating a binary, which the rule forbids.
- **The other constraints rule out only large values:**
  - no bcc gap at 1073 K needs L0 ≤ +20 to +40 kJ/mol;
  - HfNbTaTiZr single bcc at 1473 K allows about −110 to +80 kJ/mol (constant form; both ends interpolated between the computed values).

### Decision

- The DFT sets disagree, and the cleaner, larger set (ML_RHEAs) gives zero.
- The 823 K data prefer a small positive value (+5 to +10 kJ/mol), but the gain is within their scatter and within the uncertainty of the binary β boundaries.
- Such a term would change the bcc energy by only 0.2–0.4 kJ/mol at the equiatomic composition, and the HfNbTaTiZr solvus by a few K.

So **L0 = 0** (no parameter) is kept. The data-preferred +7.5 kJ/mol is recorded in
`../ternary/ternary_parameters.csv` as not adopted, for reference.

## Files

- `common.py`: the RHEA9 TDB with a bcc Nb–Ta–Ti ternary (constant, or Muggianu form), equilibrium helpers, and the boundary search along rays.
- `na2001_823K.csv`: the digitized Na & Warnes points.
- `dft_ternary.py` (generic Ti–X–Y; set X, Y at the top) → `dft/dft_ternary.txt`, `.json`, `implied_ternary.csv`.
- `dft_vs_rhea9.py` → `dft/dft_vs_rhea9.txt`. Both take the same arguments as in `../tmt_fit/`:

      python dft_ternary.py ML_RHEAs/data/C44_extended_2NN_network_descriptors.csv \
          ML_RHEAs/data/pure_elements.csv ../dft_sqs/kmesh_test/pure_elements_NbTa.csv \
          ../ternary/marker2018_dft_bcc.csv dft

- `scan.py` → `scan/scan.csv`, `scan/scan_boundary_823K.csv`; `fine_823K.py` → `scan/fine_823K.csv`.
- `scan/hfnbtatizr_solvus.csv`: `calphad_screen.py` on equiatomic HfNbTaTiZr with RHEA9 plus each variant, built with `common.tdb_text`.
- `plot_tnt.py` → `fig_tnt_fit.png` and `sections/*.csv`.
- `dft_relax/`: PBE recalculation of Ti0.5Nb0.5 (16-atom SQS, three relaxation schemes, Ti/Nb references, bcc − hcp Ti), with inputs, compressed outputs and `results.csv`.
- `marker_corrected.py` → `dft/marker_corrected.txt`: Marker's ternary with the corrected Ti0.5Nb0.5 point.

## Open

- The DFT disagreement is mostly resolved (`dft_relax/`). A residual 1–2σ difference remains; Marker's other Ti-rich cells (e.g. Ti0.75Nb0.25, +2.1 kJ/mol vs bcc Ti, against about −2.9 in ML_RHEAs, interpolated) may carry the same problem.
- The 823 K points are only three, read from a figure, and very temperature-sensitive. Better ternary data near 1000–1200 K, where the boundaries move slowly, would constrain a ternary far better than the 823 K points do.
