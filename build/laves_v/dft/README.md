# C15 Laves DFT (PBE) for the V- and W-Laves question

**Question.** RHEA9 misses the Laves phase in NbTiV2Zr, HfNbTiVZr and the CrTaVW alloys
(`../README.md`). Can DFT supply what is missing: the endmembers RHEA9 only estimates (+60 kJ/mol-formula)
and the mixing on the Laves sublattices?

**Answer: not at the accuracy needed.**
- 0 K PBE C15 formation energies differ from the phase-diagram-consistent values by up to about ±9–11 kJ/mol-atom, in both directions.
- PBE also predicts stable Laves phases in V–Nb and V–W, which have none.
- The gap to close in the alloys is 2–7 kJ/mol, so the DFT cannot decide it. No DFT Laves parameter is adopted, and RHEA9 is unchanged.

## Calculations

- **Code and setup:** Quantum ESPRESSO 7.6, PBE, PSlibrary 1.0.0 PAW, 60/650 Ry, Marzari–Vanderbilt 0.02 Ry, non-magnetic.
- **C15 cells:** the 6-atom fcc primitive cell, 8×8×8 k-points.
  - Endmembers keep the C15 symmetry (volume relaxed).
  - Mixed cells are fully relaxed. Each is the single ordered arrangement the primitive cell allows.
- **References:** bcc for all nine elements (18³ k-points); hcp Ti, Zr, Hf (16×16×10). Formation energies are relative to the SER structures.
- **bcc solid solution at V₂Nb:** 24-atom SQS (`make_sqs24.py`; correlations 0.125 / 0.083 / 0.133 vs 0.111 random). The full relaxation was stopped after its first SCF step: at about 1 h per step on 4 cores, five relaxations would have taken a day. That first-step energy is an upper bound on the bcc energy (`bcc_bound.py`).

Files:
- `make_inputs.py`, `make_sqs24.py`, `run_all.sh`, `run_list.sh`: inputs and drivers.
- `outputs/*.out.xz`: all outputs.
- `collect.py` → `results.csv`, `mixing.csv`.
- `bcc_bound.py` → `bcc_bound.txt`.

## Results

**Assessed compounds (calibration)**, formation energy per atom, kJ/mol-atom. RHEA9 is the
endmember enthalpy at 298 K:

| compound | PBE | RHEA9 | PBE − RHEA9 |
|---|---|---|---|
| ZrV₂ | +4.4 | −4.8 | +9.2 |
| HfV₂ | +3.1 | −3.5 | +6.6 |
| TaV₂ | −10.3 | −1.1 | −9.2 |
| Cr₂Ta | −13.0 | −8.9 | −4.0 |
| Cr₂Nb | −4.9 | −5.5 | +0.7 |
| Cr₂Hf | −11.6 | −10.4 | −1.2 |
| Cr₂Ti | −11.0 | −0.6 | −10.4 |
| Cr₂Zr | −4.3 | −29.1 | +24.8 * |
| HfW₂ | −16.6 | −14.1 | −2.5 |
| ZrW₂ | −13.7 | −2.9 | −10.8 |

\* The Cr–Zr assessment trades a large negative enthalpy (−87 kJ/mol-formula) against +29.9·T. Its endmember enthalpy is therefore not a physical formation enthalpy.

ZrV₂ and HfV₂ coming out unstable in PBE is consistent with their known lattice softness: they are
stabilised at finite temperature. The deviations scatter by ±9–11 kJ/mol-atom with no common
offset, so no single correction can be applied.

**Endmembers RHEA9 estimates** (+20 kJ/mol-atom):

| compound | PBE |
|---|---|
| V₂Nb | −4.1 |
| V₂W | −3.5 |
| W₂Ta | +5.0 |
| Cr₂W | +6.1 |
| V₂Ti | +9.0 |
| W₂Nb | +9.1 |

**V₂Nb against the bcc solid solution** (`bcc_bound.txt`):
- The bcc SQS V₁₆Nb₈ at its first, unrelaxed step gives +7.5 kJ/mol-atom.
- C15 V₂Nb is therefore at least 11.6 kJ/mol-atom below bcc. Relaxation cannot recover that much: the residual pressure is −16 kbar and the forces are modest.
- So PBE predicts a V₂Nb Laves phase, although the V–Nb binary has none. The same happens for V₂W: with the raw DFT energy, binary V–W gets a stable Laves phase from 800 to 2000 K (`../apply_W/checks.csv`).

**Mixing in the ordered cells** (`mixing.csv`), regular interaction per mole of formula. These are
indicative only: an ordered cell rather than an SQS, and the cancellation of errors between similar
C15 cells is assumed, not shown.

| site | pair | L (kJ/mol) |
|---|---|---|
| large | Zr–Nb (V₄ZrNb) | +7.4 |
| large | Zr–Ti (V₄ZrTi) | +6.3 |
| large | Hf–Ti (V₄HfTi) | +3.9 |
| large | Hf–Nb (V₄HfNb) | −12.0 |
| small | Cr–W in Cr₂Ta | +6.8 |
| small | V–W in V₂Ta | −59 † |

† W₂Ta was relaxed at C15 symmetry and may be unstable there, which makes this value unreliable.

- Zr does not want to share the large site with Nb or Ti. A (V)₂(Zr,Nb,Ti) Laves that dissolves the bcc formers, the "Laves-side" explanation for NbTiV2Zr, is therefore not supported.
- Hf–Nb mixing is attractive. That could matter for HfNbTiVZr, but on its own it does not create the Laves phase (`../apply_W/checks.csv`, variant `V_L_only`).

## Phase-equilibrium test (`../apply_dft.py` → `../apply_W/`)

| variant | binaries without Laves | Laves-observed alloys |
|---|---|---|
| raw DFT W endmembers (W:TA, W:NB, CR:W, V:W) | V–W gets C15 at 800–2000 K; Cr–W at 1800 K. **Fail.** | CrTaVW, Cr24Ta24Ti4V24W24: still bcc. **Fail.** |
| + small-site L from the mixed cells | same | same |
| V large-site L only | pass | NbTiV2Zr, HfNbTiVZr: still bcc. **Fail.** |

The bcc-relative V endmember variants (`V_end`, `V_end+L`) were not run. Their premise, that DFT gets
C15 against bcc right for V₂X, is contradicted by V₂Nb.

## Conclusion

- DFT does not reproduce the binary Laves stabilities, either the assessed ones or the absences, to better than about 10 kJ/mol-atom. The multicomponent gap is 2–7 kJ/mol. These Laves questions therefore need **phase-equilibrium data**: Laves compositions and fractions in annealed Nb–V–Zr, Ti–V–Zr and Hf–Nb–V alloys, and W solubility in (Cr,V)₂Ta.
- What DFT does indicate: Zr–Nb and Zr–Ti mixing on the Laves large site is repulsive. The missing stability in NbTiV2Zr is therefore more likely on the bcc side (positive bcc ternaries in Nb–V–Zr / Ti–V–Zr) or a cooling product, as already seen for NbTiVZr.
- Better DFT would need finite-temperature free energies (phonons or AIMD for the soft V-Laves) and full SQS relaxations of the bcc references. That costs far more than these cells, and is listed in TASKS.md as optional.
