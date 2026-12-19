# Remaining tasks

Pinned list of open work, as of 2026-12-18 (after commit 84f0dd1, the Ti–Mo–Ta ternary).
Tick items off here when they are done. Each item names the evidence that should decide it,
following the repository rule: **DFT proposes, phase equilibria decide**. Ternaries must not
compensate for binary errors.

## Done (for reference)

- [x] RHEA6-SGTE and RHEA9-SGTE built from the SGTE binary collection. All 36 binaries are reproduced exactly.
- [x] As-cast validation: 62 MPEA alloys; feasibility count for an ML classifier (`feasibility/`).
- [x] DFT check of the bcc binaries against the ML_RHEAs SQS set, with a k-mesh test (`build/dft_sqs/`).
- [x] Mo–Ti refit (`build/timo_refit/`).
- [x] Mo–Ta refit (`build/mota_refit/`).
- [x] Hf/Zr binaries check: all nine kept (`build/hfzr_check/`).
- [x] Ti–Mo–Ta bcc ternary: L0 = +20000 adopted, Marker's value rejected (`build/tmt_fit/`).
- [x] Ti–Nb–Ta bcc ternary: none adopted; Marker's rejected, and the cause of the HfNbTaTiZr split found (`build/tnt_fit/`).
- [x] Ti–Nb–Ta DFT disagreement traced to one Marker binary energy (Ti0.5Nb0.5), checked by a PBE recalculation (`build/tnt_fit/dft_relax/`).
- [x] Ti-corner hcp solvus: both binaries match the α-Ti data, and Nikitin's corner points are internally inconsistent; no hcp ternary (`build/hcp_check/`).

## Database: thermodynamics

1. **Ti–Nb–Ta: remaining DFT difference (low priority).**
   - Mostly resolved (`build/tnt_fit/dft_relax/`): Marker's Ti0.5Nb0.5 SQS energy is 4.0–4.5 kJ/mol too high (PBE recalculation, all three of their relaxation schemes). Corrected, their ternary is −20 ± 7 kJ/mol, against ML_RHEAs +11 ± 11 (−19 vs −9 with L2), and the decision (no ternary) stands.
   - Optional: recompute Marker's Ti0.75Nb0.25 and the Ti-rich ternary cell the same way; they look high too.
   - Ternary phase data near 1000–1200 K would constrain a ternary better than the 823 K points do.
2. **Ti–Mo hcp binary: optional small refinement (low priority).**
   - The Ti-corner check is done (`build/hcp_check/`): RHEA9 is unchanged and no hcp ternary is added.
   - RHEA9 puts Mo in α-Ti at 0.26–0.29 at.%, against Hansen's ≈ 0.4 at.%; the assessments span 0.19–0.56 at.%. A shift of about −3 kJ/mol in L(HCP_A3,MO,TI;0) would match.
   - Do it only if newer binary α-solubility data confirm the value (refit the α target in `build/timo_refit/`).

3. **Ternaries beyond Ti–X–Y that control Laves/HCP in the as-cast failures.**
   - Systems: Hf–Ti–Zr–Ta, Hf/Zr–V–Nb, Cr–Nb–Ti.
   - Multiphase recall is only 3/12, and CrNbTaTi is the one single-bcc miss.
   - These need open phase-equilibrium data or new DFT (SQS and Laves endmembers).
4. **Laves solubility.**
   - Laves dissolves only Hf, Mo and Zr (Nb, Ta and Ti are missing), and the 76 estimated endmembers are set clearly unstable.
   - DFT C15/C14 endmember energies for Nb, Ta, Ti, V and W would replace the estimates.
5. **Cr–Ti C36.**
   - The selected assessment (Saunders 1998) has no C36, although TiCr₂ is C36 at high T.
   - Check other open Cr–Ti assessments.
6. **Hf/Zr references.**
   - The DFT pair signal for Hf/Zr–Mo/Nb/Ta changes sign with the bcc Hf/Zr/Ti reference.
   - Revisit only with a better reference (e.g. phonon-stabilised bcc or AIMD), not by refitting the binaries.
7. **Ti–Mo bcc gap.** The disputed bcc miscibility gap (Terauchi 1977) is not reproduced. Keep it documented; no action unless new data appear.
8. **Al (9 + Al).** Al binaries and an ordered bcc (A2/B2) model are needed for Al-containing RHEAs.

## Validation

9. **Annealed-alloy benchmark.**
   - Use equilibrium (annealed) phase data rather than as-cast; this is the proper test of CALPHAD.
   - Start from HfNbTaTiZr (`validation/annealed_HfNbTaTiZr.py`) and extend it to Mo-, V-, Cr- and W-containing alloys.
10. **Curation of the as-cast set.** Resolve the conflicting labels (`conflict` column) and add DOIs for each observation before using it for the ML model or the paper.

## ML and paper

11. **ML as-cast phase model.**
    - Feasibility is done.
    - Train it on composition + CALPHAD features (solvus, bcc window, freezing range) plus the ML_RHEAs descriptors, and compare with CALPHAD alone (AUC 0.72 overall, 0.52 within six elements).
12. **Paper: an open CALPHAD database for RHEAs.**
    - Methods: sources, merging, Laves harmonisation, the DFT checks, and the refits (Mo–Ti, Mo–Ta), the Hf/Zr check and the Ti–Mo–Ta ternary.
    - Validation: binaries, as-cast and annealed.
    - Limitations.
    - Figures exist in each `build/*/` folder.
13. **Release.**
    - Open a pull request from `claude/rhea6-sgte-database-1797526242` when ready (not opened yet).
    - Tag a version, and archive it with a DOI (e.g. Zenodo).
