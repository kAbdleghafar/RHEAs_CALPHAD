# Sources for the Al ternaries that RHEA10 does not have yet (search of 2026-12-29)

RHEA10 has a ternary bcc term for 8 of the 36 possible systems Al + two metals. Three alloy families give 19 of the 29 wrong answers in the single-phase test (`../pooled_v11.csv`):
Al-Nb-Ti-V-Zr (7), Al-Ta-Zr with Ti (7), Al-Cr-Mo-Ta-Ti (5). Titles, journals and DOIs come from Crossref, OpenAlex and the search results. **None of the papers marked "ask" has been read.** No parameter was changed.

| System | Source | Access |
|---|---|---|
| Al-Ti-V | Lindahl et al., Calphad 51 (2015) 75, doi:10.1016/j.calphad.2015.07.002; the supplement has the file `AlTiV.TDB` (list of avdwgroup.engin.brown.edu) | ask |
| Al-Ti-V | Lu et al., Metall. Mater. Trans. A 45 (2014), doi:10.1007/s11661-014-2317-y; file at NIMS (cpddb), login needed | ask |
| Al-Ti-V | MatCalc `mc_ti_v2.03.tdb` (Povoden-Karadeniz, open, ODbL): L(bcc; Al,Ti,V) = -40000, +20*T, -40000 | read |
| Al-Nb-V | dos Santos et al., Calphad 74 (2021) 102321, doi:10.1016/j.calphad.2021.102321; thesis in Portuguese, teses.usp.br, tde-21062022-092931 (no connection) | ask |
| Al-Nb-V, measured | Wang et al., J. Phase Equilib. Diffus. (2019), doi:10.1007/s11669-019-00737-9: 1100 and 1200 °C | ask |
| Al-V-Zr | no assessment found; measured: Zhu et al. (2018), doi:10.1007/s11661-018-4532-4 (800 °C), Barros et al., Calphad 84 (2024) 102663, doi:10.1016/j.calphad.2024.102663 (liquidus, with a thermodynamic extrapolation) | ask |
| Al-Cr-Mo | Wang et al., J. Phase Equilib. Diffus. (2023), doi:10.1007/s11669-023-01076-6: experiment and description | ask |
| Al-Nb-Ta | Wu et al., Calphad (2026), doi:10.1016/j.calphad.2026.102987: experiment and assessment | ask |
| Al-Mo-Nb | Oh and Lee, Calphad (2026), doi:10.1016/j.calphad.2026.102919: assessment | ask |
| Al-Cr-V | Wang et al., Calphad (2023), doi:10.1016/j.calphad.2023.102579: Al-V and Al-Cr-V | ask |
| Al-Ta-V | Wang et al., J. Phase Equilib. Diffus. (2024), doi:10.1007/s11669-024-01102-1: experiment and assessment | ask |
| Al-Cr-Zr | Ye et al., J. Alloys Compd. (2026), doi:10.1016/j.jallcom.2026.192090 | ask |
| Al-Hf-Ti | Xiao et al., Calphad (2025), doi:10.1016/j.calphad.2025.102865 | ask |
| Al-Mo-V | Hu et al., J. Min. Metall. B (2017), doi:10.2298/jmmb161110005h, open journal | ask (site refuses automatic access) |
| **Al-Ta-Zr** | **nothing found**, neither a diagram nor an assessment | DFT or own alloys |
| **Al-Mo-Ta** | **nothing found**; a review of 2006 (doi:10.1007/s11669-006-0021-3) calls the diagram unknown | DFT or own alloys |

## What to watch

- **A ternary term belongs to its binaries.** MatCalc's bcc Al-V is -136730 + 14.4*T, +131633 - 43*T; RHEA10 has -89400 + 16.46*T, -6000 (18Ber). The MatCalc Al-Ti-V term cannot be copied. Its negative sign would also make bcc still more stable, and bcc is already too stable in Al-Nb-Ti-V-Zr.
- The authors of the Al-Nb-V and Al-Ti-V papers both report (abstracts) that the choice of Al-V is unclear or decides the ternary. Al-V therefore has to be checked first, against the measured ternary sections.
- The alloys of `../test` to `../test5` are known by now. A new version needs new blind alloys.
