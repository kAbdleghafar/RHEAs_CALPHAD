# Annealed-alloy benchmark (RHEA9 at the heat-treatment temperature)

As-cast phases depend on cooling, so they test CALPHAD only indirectly. Heat-treated alloys test it
directly: the phases present at the anneal temperature should be the equilibrium ones.

## Data (`annealed_benchmark.csv`)

- **29 entries:** 25 annealed and 4 sintered, 26 compositions.
- **Elements:** all within Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr.
- **Source:** the compilation of Omprakash et al., arXiv:2611.26866 (2026), Table 1. Entries with processing "Anneal" or "Powder" were taken; each row names the primary reference.
- **Observed labels:** as compiled. "Sec." is an unspecified second phase. The Fazakas et al. (2014) rows were checked against the paper: it anneals for 600 s at 573, 773, 973 and 1173 K, so the compilation's 1073 K and 873 K for HfNbTiVZr are corrected to 1173 K and 973 K.
- **Three entries are excluded** from the scores (`exclude = True`), because the observation is probably not the equilibrium state at T:
  - **HfNbTaZr at 2073 K, BCC+HCP:** hcp cannot be stable at 2073 K, so it formed on cooling.
  - **HfNbTiVZr at 973 K, BCC:** 600 s only, and the same paper finds Laves at 1173 K, so 973 K is likely kinetically limited.
  - **NbTiVZr at 1473 K, BCC+Sec.:** Senkov et al. (2013) call it essentially single-phase bcc, with fine intragranular precipitates. King et al. (Data in Brief 24 (2019) 103921) find bcc + hcp after cooling at 2 K/min from the same anneal. The precipitates are therefore likely cooling products.

## Method

`run_annealed.py` uses the screening engine of `../../calphad_screen.py`, with the anneal
temperatures added as report temperatures. It runs seeded repeated equilibria with all RHEA9
phases, so bcc miscibility gaps are found. `score_annealed.py` then makes two checks:
- **Class:** single bcc vs multiphase.
- **Phase type:** each phase named in the observation (Laves, HCP, a second BCC) must be predicted. "Sec." accepts any second phase.

Output: `annealed_rhea9.csv` and `annealed_validation.md`.

## Result (26 scored entries)

| | predicted single BCC | predicted multiphase |
|---|---|---|
| observed single BCC | 10 | 0 |
| observed multiphase | 2 | 14 |

- Class accuracy 0.92. Single-BCC recall 1.00, multiphase recall 0.88.
- The second-phase type matches in 9 of 16 multiphase entries.
- This is much better than the as-cast test (multiphase recall 0.23), as expected for an equilibrium model.

**Correct, including the phase:**
- **Cr-containing alloys with a second phase:** all seven annealed (CrMoTaTi, CrNbTaTi, CrNbTiW, Cr3NbTiZr, CrNbTiZr, CrNbTiVZr, CrHfNbTiZr) and the sintered CrMoNbTiW. All get C15 except CrNbTiW, which gets a second bcc (observed: an unidentified second phase). Its solvus, 1678 K, is only 5 K above the anneal.
- **MoNbTaTiZr (BCC+BCC at 1273 K).**
- **The single-bcc alloys:** HfNbTaTi, HfNbTiZr, HfMoNbTiZr, HfNbTaTiZr at 1473 K, MoNbTaTi, NbTaTiW, MoNbTaTiW and CrMoNbTi. The CrMoNbTi solvus is 1580 K, 93 K below its 1673 K anneal (1636 K before the Cr–Ti swap to Flores 2024, `build/crti_check/`).

**Misses** (all are Laves or hcp phases that RHEA9 does not form):

| entry | observed | RHEA9 | diagnosis (`../../build/laves_v/`) |
|---|---|---|---|
| NbTiV2Zr, 1473 K | 2BCC + Sec. | BCC | C15 (≈ZrV₂) short by 5.0 kJ/mol |
| HfNbTiVZr, 1173 K (600 s) | BCC + Laves | BCC (solvus 1011 K, second bcc) | C15 (≈(Hf,Zr)V₂) short by 2.8 kJ/mol (1.8 at 1073 K) |
| CrTaVW, Cr24Ta24Ti4V24W24, Cr23Ta23Ti7V23W23 (sintered 1773 K) | BCC + Laves | BCC + BCC | C15 ((Cr,V)₂Ta) short by 3.3–4.1 kJ/mol; class right, phase wrong |
| HfNbTaTiZr, 1073 K (nanocrystalline) | BCC + HCP | BCC + BCC | hcp appears only lower (773 K: BCC + HCP, matching apart from the second bcc) |

## What this says about the as-cast misses (TASKS.md item 3)

- **CrNbTaTi** (the one single-bcc as-cast miss) is kinetic. It is bcc as cast but bcc + Laves after 1673 K (Coury 2018). RHEA9 predicts 16% C15 at 1673 K. No Cr–Nb–Ti ternary is needed for it.
- **Hf–Ta–Ti–Zr with 12–17% Ta** (as-cast BCC+HCP, Huang et al., Adv. Mater. 2017) are metastability-engineered alloys: the hcp is martensite. That is outside equilibrium CALPHAD, so no Hf–Ti–Zr–Ta ternary is indicated.
- **The V-Laves alloys** (HfNbTiVZr and NbTiV2Zr, annealed) are the real thermodynamic gap. The as-cast "Laves" of HfNbTiVZr is an unknown metastable phase (Fazakas 2014; `../curation/`). The binaries ZrV₂ and HfV₂ are right. The multicomponent Laves is a few kJ/mol short, and the V:Nb and V:Ti endmembers cannot close that gap without creating Laves phases in binary V–Nb and V–Ti. A ternary description is needed (Nb/Ti–V–Zr, Hf–V–Nb), from ternary phase data or new DFT. The ML_RHEAs SQS set has no V.
- **W-containing Laves alloys** (sintered CrTaVW family) need W solubility in the Laves phase. The as-cast HfNbTaTiWZr and HfMoNbTaTiWZr are two disordered bcc phases, not Laves (Wang et al. 2019; `../curation/`), and RHEA9 predicts bcc + bcc for them. All W endmembers except Hf–W are the +60 kJ/mol estimates (TASKS.md item 4).

## Limits

- Anneal times and cooling rates are not in the compilation. Some second phases may have formed on cooling, as in the excluded NbTiVZr entry.
- "Sec." hides the phase identity in 4 entries.
- The labels were not rechecked against every primary paper.
- 29 entries are a start. More annealed data (TASKS.md item 9) would firm up the statistics, especially for multiphase alloys without Cr.
