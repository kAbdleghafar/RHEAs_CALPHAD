# Remaining tasks

Pinned list of open work, as of 2026-12-19 (after the Cr–Ti swap to Flores 2024).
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
- [x] C15 Laves DFT (22 cells and references): too inaccurate (±10 kJ/mol-atom) for the V/W-Laves question; no parameters adopted (`build/laves_v/dft/`).
- [x] Annealed benchmark started (29 entries) and the as-cast misses sorted into kinetic vs thermodynamic (`validation/annealed/`, `build/laves_v/`).
- [x] Ti-corner hcp solvus: both binaries match the α-Ti data, and Nikitin's corner points are internally inconsistent; no hcp ternary (`build/hcp_check/`).
- [x] As-cast curation: 89 observations with DOIs; 20 alloys checked against the papers (10 confirmed, 8 corrected, 2 conflicts). All 9 multiphase misses have a non-equilibrium origin (martensite, segregation, a metastable phase); the as-cast "Laves" of HfNbTiVZr and the two W alloys were wrong. The measured bcc + bcc partitioning follows the RHEA9 tie-lines (`validation/curation/`).
- [x] ML as-cast classifier (200 reliable alloys after dropping 18, grouped CV): no trained model beats CALPHAD alone; the T0(bcc/hcp) martensite criterion raises the CALPHAD rule from MCC 0.48 to 0.61 on the 82 alloys with checked labels; Scheil reproduces the measured segregation but does not predict the bcc + bcc label (`ml/`).
- [x] Cr–Ti: eight open assessments compared; Flores 2024 (C14/C15/C36, Cr₂Ti enthalpy consistent with PBE) harmonised and adopted in place of Saunders 1998 (no C36, Cr₂Ti enthalpy −0.6 vs PBE −11 kJ/mol-atom). Benchmarks unchanged (`build/crti_check/`).

## Database: thermodynamics

1. **bcc split in HfNbTaTiZr (mostly resolved), and Ti–Nb–Ta.**
   - Protected from oxygen, HfNbTaTiZr is single bcc after 1000 h at 1173 K (Poulain et al. 2024). RHEA9 split it below 1288 K.
   - **Fixed on Hf–Nb data** (`build/hfnbtatizr_split/`): Hf–Nb changed from Fernández Guillermet 1996 to Ghosh 2002. The solvus is now 1208 K; the remaining 35 K is within the uncertainty of the other data. HfNbTaTiZr stays a test.
   - **Hf–Ta settled:** RHEA9 matches the gap measured by Krug et al. 1975, who explain the contrary result of Carpenter 1971 by oxygen.
   - Still useful: tie-lines in the Hf ternaries, or an oxygen-protected anneal of HfNbTaZr at 1273 K (RHEA9: bcc + bcc up to 1451 K).
   - The Ti–Nb–Ta DFT difference is low priority:
   - Mostly resolved (`build/tnt_fit/dft_relax/`): Marker's Ti0.5Nb0.5 SQS energy is 4.0–4.5 kJ/mol too high (PBE recalculation, all three of their relaxation schemes). Corrected, their ternary is −20 ± 7 kJ/mol, against ML_RHEAs +11 ± 11 (−19 vs −9 with L2), and the decision (no ternary) stands.
   - Optional: recompute Marker's Ti0.75Nb0.25 and the Ti-rich ternary cell the same way; they look high too.
   - Ternary phase data near 1000–1200 K would constrain a ternary better than the 823 K points do.
2. **Ti–Mo hcp binary: optional small refinement (low priority).**
   - The Ti-corner check is done (`build/hcp_check/`): RHEA9 is unchanged and no hcp ternary is added.
   - RHEA9 puts Mo in α-Ti at 0.26–0.29 at.%, against Hansen's ≈ 0.4 at.%; the assessments span 0.19–0.56 at.%. A shift of about −3 kJ/mol in L(HCP_A3,MO,TI;0) would match.
   - Do it only if newer binary α-solubility data confirm the value (refit the α target in `build/timo_refit/`).

3. **V-Laves ternaries (narrowed by the annealed benchmark).**
   - `validation/annealed/`, `build/laves_v/`: the real thermodynamic gap is the (Zr,Hf)V₂ Laves in NbTiV2Zr (1473 K) and HfNbTiVZr (1173 K, 600 s; the as-cast "Laves" is an unknown metastable phase, `validation/curation/`). RHEA9's C15 was short by 5.0 and 2.8 kJ/mol (now 1.9 and 1.4); the ZrV₂ and HfV₂ binaries are right.
   - NbTiVZr (Yurchenko 2016, full text) is not a V-Laves case: its "C15" is Ti-rich (Ti77Nb9V9Zr5 at 1273 K). It shows the bcc separating into Nb–V-rich and Zr-rich phases, which RHEA9 missed by only 1–3 kJ/mol. The earlier 5.8–7.4 kJ/mol limit is withdrawn.
   - **V–Zr, Nb–V–Zr and Ti–V–Zr done** (`build/vzr_ternary/`), from the full texts of Cui 2016, Sun 2024 and King 2019 supplied by the user:
     - V–Zr replaced by Cui 2016; Sun's C15/C14 parameters added (V is now in C14); a Ti–V–Zr bcc term of +26 kJ/mol fitted.
     - Annealed benchmark accuracy 0.71 → 0.83 on the same 41 entries. As-cast accuracy is unchanged (0.85), but its AUC falls from 0.75 to 0.71.
     - Cost: single-bcc as-cast Nb–Ti–V–Zr alloys rank less stable, and the T_solvus/T_solidus AUC on the 82 checked ML alloys falls from 0.74 to 0.67. The window rule finds the same alloys.
     - **hcp in NbTiVZr checked** (`build/hcp_nbtivzr/`): the reported hcp phases were annealed above their transus, so no hcp parameter is added. Forcing one in contradicts the Nb–Ti–Zr section at 973 K.
     - Correction: the V–Zr binary was partly to blame (eutectoid 1046 K against about 1070 K measured).
   - **Still open:** C15 is 1.6 kJ/mol short in NbTiV2Zr and 1.1 in HfNbTiVZr. Next candidates: Hf–Nb–V and Hf–V–Zr data.
   - **What a fix would gain** (`build/laves_v/vw_sensitivity/`, items 3 and 4 together, best case): annealed class 0.89 → 0.89–0.90, phase type 18 → 21–25 of 41, as-cast and ML rules unchanged. It improves the phase type, not the class.
   - To add when the as-cast and ML sets are next extended: NbVZr (bcc + C14 + C15 as cast, Li 2021), and NbTiVZr₀.₅ and NbTiVZr₂ (single bcc by XRD, King 2019).
   - The V:Nb / V:Ti endmembers cannot close the gap without making Laves stable in binary V–Nb / V–Ti. It needs a ternary (Laves large-site mixing, or bcc Nb–V–Zr / Ti–V–Zr / Hf–Nb–V).
   - C15 DFT done (`build/laves_v/dft/`): it cannot decide this. PBE is off by ±9–11 kJ/mol-atom on the assessed Laves phases, and it predicts false V₂Nb / V₂W Laves phases. It found Zr–Nb / Zr–Ti large-site mixing repulsive, but the measured Laves phases in Nb–V–Zr dissolve much Nb, so this does not rule out a Laves-side fix.
   - What remains: Laves compositions in Senkov 2013 and Fazakas 2014, and ternary data with Hf.
   - Dropped from this item: Cr–Nb–Ti (CrNbTaTi as cast is disputed, single bcc or with Laves; RHEA9 predicts the Laves seen after 1673 K) and Hf–Ti–Zr–Ta (the as-cast hcp is martensite).
4. **Laves solubility.**
   - The estimated Laves endmembers (83, set clearly unstable) leave most cross-solubilities out: e.g. Nb, Ta, V and W are not C36 constituents at all, and W has assessed endmembers only in HfW₂ and ZrW₂.
   - DFT C15/C14 endmember energies for Nb, Ta, Ti, V and W would replace the estimates.
   - W first: the sintered CrTaVW alloys show (Cr,V)₂Ta Laves, but RHEA9 gives bcc+bcc, missing by 2.9–3.5 kJ/mol at 1773 K, because Cr:W and V:W are estimates (`build/laves_v/`).
   - 0 K DFT endmembers are not accurate enough (`build/laves_v/dft/`): the raw V₂W / Cr₂W values create Laves phases in binary V–W / Cr–W, and they still give no Laves in CrTaVW.
   - Options:
     - finite-temperature DFT (phonons or AIMD) for a few key endmembers, with full SQS bcc references (costly);
     - fit the estimates to measured Laves solubilities, where they exist.
5. **Cr–Ti C36: done** (`build/crti_check/`).
   - Flores 2024 replaces Saunders 1998, harmonised to the Laves convention. All 36 binaries are reproduced, and the annealed (0.92, 9/16) and as-cast scores are unchanged.
   - Left open: the C15→C36 temperatures disagree between the older diagram (1073 K on one side and 1493 K on the other) and Flores' DTA (about 1420–1450 K on both sides). The full Flores paper (not reachable here) should be checked for the tie-line data before the paper is written.
6. **Hf/Zr references.**
   - The DFT pair signal for Hf/Zr–Mo/Nb/Ta changes sign with the bcc Hf/Zr/Ti reference.
   - Revisit only with a better reference (e.g. phonon-stabilised bcc or AIMD), not by refitting the binaries.
7. **Ti–Mo bcc gap.** The disputed bcc miscibility gap (Terauchi 1977) is not reproduced. Keep it documented; no action unless new data appear.
8. **Al (9 + Al).** Al binaries and an ordered bcc (A2/B2) model are needed for Al-containing RHEAs.

## Validation

9. **Annealed-alloy benchmark (extended).**
   - `validation/annealed/`: 103 entries, 92 scored. Class accuracy 0.89. First run on the 43 strictly blind entries: 40 right. Second-phase type right in 18/41.
   - **Mo–V: done** (`build/mov_check/`). RHEA9 uses a refit (DFT enthalpy, entropy and liquid from the melting data, no bcc gap). CrMoNbV at 1673 K is right.
     Open: the entropy term is large (0.5 J/mol/K of mixing entropy left at x = 0.5). Rudy (1969) was read and does not settle it (Rudy's own curves would need an even larger term). Activity data or phonon calculations would test it.
   - **V–W: done** (`build/vw_check/`). RHEA9 uses a refit (DFT enthalpy, liquid from the solidus of Rudy 1969, no bcc gap). No scored prediction changes.
     Open: the bcc excess Gibbs energy is uncertain by about ±2.5 kJ/mol, because the liquidus is.
   - **Ti–W: done** (`build/tiw_check/`). RHEA9 uses Spitaler and Romaner (2025), which matches the bcc gap and melting data of Rudy (1969), the eutectoid and DFT. No as-cast class changes; CrNbTiW at 1673 K is now a miss (solvus 22 K below the anneal).
     Open: the mixing entropy is negative in W-rich alloys. Phonon calculations or activity data would test it.
   - **CrMoNbV C15** (measured at 1373–1473 K) is about 1 kJ/mol short of stable (4 before the Cr–Nb–V parameter): see item 4.
   - More data still useful: Mo + V, W, Hf + V. Leads: Metals 13 (2023) 343 (HfₓTi₁₋ₓNbVZr, one month at 873 K), Cao et al. (HfNbTiZr, 100 h).
10. **Curation of the as-cast set: done as far as reachable** (`validation/curation/`).
    - All 89 observations carry a DOI. The labels are curated, the MPEA label is kept as `observed_class_mpea`, and `curation_status` is added.
    - The five user-supplied papers resolved the disputes (HfNbTiVZr, HfMoNb2Ti2Zr2), the MoNbTaTiZr mechanism and the W alloys.
    - Open:
      - NbTaTiZr (single bcc in two papers, two bcc in one) and CrNbTaTi (single bcc vs bcc + Laves) stay in conflict between papers, probably because of casting conditions;
      - 42 alloys are verified only by the MPEA label.

## ML and paper

11. **ML as-cast phase model (done for the available data, `ml/`).**
    - 200 reliable alloys (60 curated, 118 from the Peivaste compilation, 22 from the user spreadsheet with labels checked in the papers), 37 multiphase. 18 were dropped as unreliable (`ml/data/dropped.csv`): sintered CrTaVW, untraceable Ti-rich / TiZr "single bcc" labels, and self-contradictory records.
    - With grouped CV by element system, no trained model beats CALPHAD alone on the checked labels reliably (best AUC difference +0.14, but only through fragile first-phase flags; `ml/README.md`). The empirical descriptors do not transfer between the tiers.
    - On the 22 new alloys, unseen when the rules were set, T_solvus/T_solidus had AUC 0.96, but only 0.55 with the current database (0.86 without the five doubtful alloys). They are only four composition series.
    - T0(bcc/hcp) adds real information: "window < 100 K or T0 > 600 K" gives balanced accuracy 0.79 and MCC 0.73 on the curated tier (0.73 and 0.61 with the new alloys).
    - Scheil (`ml/scheil.py`) reproduces the measured MoNbTaTiZr segregation, but its spread does not predict the reported bcc + bcc (AUC 0.44).
    - Revisit only with more curated data (the LLM-set leads, post-2020 papers; arc-melted CrTaVW is a lead) or uniform characterisation.
12. **Paper: an open CALPHAD database for RHEAs. First draft in `paper/`.**
    - All sections are written, including abstract and conclusions. Shortened on 25 December 2026: details are in `paper/supplement.md`. Cover letter and AI statement are drafted; authors, funding and competing interests are missing. Open points are listed in `paper/README.md`.
    - Methods: sources, merging, Laves harmonisation, the DFT checks, the refits (Mo–Ti, Mo–Ta), the Cr–Ti choice, the Hf/Zr check and the Ti–Mo–Ta ternary.
    - Validation: binaries, as-cast (curated labels, T0 criterion, ML comparison) and annealed.
    - Limitations.
    - Melting temperatures of multicomponent alloys: tested in `validation/melting/`, Sections 3.5 and S7. The solidus is mostly too low (58 K on average in Nb–Ti–Zr, up to 150 K).
      Leads not read: Nb–Mo–V, Nb–Mo–W and Nb–W–Zr solidus maps (only abstracts found).
    - First phase to solidify in Cr–Nb–Ta and Cr–Nb–V: tested in `validation/primary_phase/`, Sections 3.5 and S8. A ternary Laves parameter for Cr–Nb–V, fitted to the 1623 K tie-lines only, was adopted on 23 December 2026 (`build/crnbv_ternary/`).
      Open: Fedotov's 1173 K section conflicts with it and with other data; the original paper (1974) was not seen.
    - Figures exist in each `build/*/` folder.
13. **Release 1.0.2** (tag `v1.0.2`; doi:10.5281/zenodo.25627993 always leads to the newest version): **published on 28 December 2026**, doi:10.5281/zenodo.25721687, through the GitHub–Zenodo link. The archive was compared with the tag: all files are the same.
    - New in 1.0.2: the false Al2Ti phase of RHEA10 is repaired, the app and the screening script report Al compounds without Al, automatic tests.
    - Version 1.0.1: 25 December 2026, doi:10.5281/zenodo.25631712.
    - RHEA10 has its final name and the two lost magnetic terms (all tests repeated, results unchanged); all databases can be rebuilt from the repository; `make_release.py` makes the archive from the tagged state.
    - Version 1.0.0 (doi:10.5281/zenodo.25627994) was archived before Al was in the app and before the ternary scores were corrected; the databases are the same. The private draft 25565130 is not used any more.
    - `.gitattributes` keeps `paper/` out of the archive that GitHub gives to Zenodo.
    - Optional for the paper: a short application section, the 172 front alloys of ML_RHEAs screened with RHEA9 (`results/rhea9_front/`). The other 828 were screened with RHEA6 only.
14. **GUI: done** (`gui/`). A browser app: one alloy, a list of alloys, binary diagrams, and what was tested. Runs on the user's computer.
    - Alloys with Al use RHEA10, with a warning. Checked: all 118 calculated states of heat-treated alloys with four or more elements (108 of them are scored in the paper) give the phases of the stored results, the nine Al binaries agree with
      direct equilibrium calculations, and the 36 binaries and three alloys without Al are unchanged.
    - Optional: host it on Streamlit Community Cloud (needs the owner's GitHub sign-in; steps in `gui/README.md`).
15. **Strength model: first test done** (`strength/`, a separate study, not part of the database paper).
    - 250 compressive yield strengths of 85 alloys, rules fixed before scoring. RHEA9 features do not improve the estimate (gain −1.0 MPa, 95 % interval −14.9 to +12.3).
    - The model with descriptors alone has an error of 156 MPa (R² 0.82) in the internal test and 129 MPa on 16 newer compression tests.
    - Revisit only with uniform data (one laboratory, with grain size, oxygen and measured phase fractions).
16. **Al as a tenth element (version 11 is final; `build/al/`).**
    - All nine Al binaries are in the SGTE collection and use RHEA9's element functions. RAPTOR has no Al.
    - Done: binaries, build, ternary terms, tests; the trial database is at version 11 (there is no version 9) (`build/al/README.md`).
    - B2 ordering temperatures of ternary alloys compared (`build/al/b2_order/`): too high in Ti-rich alloys, too low in Nb-rich alloys with 11-18 % Al.
    - B2 ordering: DFT cells with little Al done (too weak against the measurements, not used). Correction of B2 together with disordered bcc: adopted in Al-Nb-Ti (error of the ordering temperature 133 -> 26 K, version 10), failed in Al-Cr-Ti (B2 there about 280 K too stable, stays a known limit). No further attempt (`build/al/b2_order/README.md`).
    - Old test alloys with version 10: superalloys as before (B2 4 of 7), third test 4 instead of 2 of 9, ordering temperature worse by 22 K because of the alloys with Mo (`build/al/test/README.md`).
    - Blind test of version 10 (`build/al/test4/`): whole phase set right in 2 of 14 new alloy states; without Zr 4 of 5 (all rows), with Zr 0 of 14. The Laves phase of Al-V-Zr and Al-Mo-Zr is missing (1 to 5 kJ/mol short of stable).
    - Version 11 (frozen 29c6dbd): Laves phases of Al-Mo-Zr (published assessment, four constants refitted: 17 of 30 measured alloys, was 5) and Al-V-Zr (one fitted value, not supported by DFT: 15 of 16, was 6) (`build/al/alvzr_almozr/`). All old tests unchanged; in the alloys of test 4 the Laves phase is still 0.4 to 3.0 kJ/mol short.
    - Blind test of version 11 (`build/al/test5/`): 7 of 12 new alloy states right, not passed (Al-Zr phase 9 of 12, most frequent answer 10). Al-Ta-Ti-Zr: second bcc phase 50 to 100 K too low; the Al-Ta-Zr terms are estimates.
    - In the paper since 25 December 2026 (now sections 2.7, 3.7, 4.5, S10, S11; tables 5 and S7; figure 6). Pooled score over all tests: single-phase bcc or not 79 of 108 states (first calculation 66, fixed answer 69); B2 found in 3 of 22.
    - Al part of the paper reviewed and open databases searched again on 25 December 2026 (`paper/README.md`): 79 of 108 is not significantly better than a fixed answer (69); without the ternary terms it is 64; whole phase sets 42 of 93, fixed answer 36. No other open database describes Al with all nine metals.
    - Version 11 and the paper text are in `main` since 25 December 2026. Released file: `database/RHEA10-SGTE.tdb`. Al is in the app since 25 December 2026.
    - The search for the equilibrium was improved for the app and all results of version 11 were calculated again: alloys with four or more elements unchanged, ternary phase sets 151 instead of 153 of 248
      (`build/al/README.md`, "Better search"). Error up to release 1.0.1: RHEA10 without Al is wrong in Nb–Ti below 880 K.
    - **Repaired on 28 December 2026** after an audit found the same error with up to 3 at.% Al: one endmember of Al2Ti raised by 5 kJ/mol of atoms; every test with Al repeated, no result changed.
      Raising 14 such endmembers was tried and rejected (ternary systems 151 -> 147 of 248) (`build/al/README.md`, "Repair").
    - **Next version of the Al part (1.1), step 1 done on 29 December 2026:** sources for the missing Al ternaries searched (`build/al/next_ternaries/README.md`). Assessments exist for Al-Nb-V, Al-Ti-V, Al-Cr-Mo and others; nothing for Al-Ta-Zr and Al-Mo-Ta. Trial with Al-Nb-Ta, Al-Nb-V and Al-Ti-V (`build/al/next_ternaries/trial/`, not adopted): these ternaries 146 -> 233 of 278, alloys with four or more elements 79 -> 80 of 108. Al-Mo-Nb added to the trial (`build/al/almonb/`): 11 -> 45 of 58, other scores nearly unchanged; not for the paper. Open: Al-V-Zr (Laves phase in Al-Nb-Ti-V-Zr), a new blind test before a release. Al-Cr-Mo and Al-Ta-V added on 30 December 2026 (four papers supplied by the author; `build/al/altav/trial/`, not adopted): Al-Cr-Mo 17 -> 23 of 31, Al-Ta-V 5 -> 20 of 35, alloys with four or more elements 81 of 108 (1.0.2: 79), no loss in any ternary. Al-V-Zr checked against Zhu 2018, no change needed. DFT with 16-atom alloy cells for B2 temperatures (`build/al/b2_sqs/`) failed the test on Al-Nb-Ti, Al-Ta-Ti and Al-Mo-Ti (Mo +528 K, limit 100 K) and is not used; B2 in Al-Mo-Nb and Al-Mo-Ta needs measurements.