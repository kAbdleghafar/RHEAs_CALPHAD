# Annealed-alloy benchmark (RHEA9 at the heat-treatment temperature)

As-cast phases depend on cooling, so they test CALPHAD only indirectly. Heat-treated alloys test it
directly: the phases present at the anneal temperature should be the equilibrium ones.

## Data (`annealed_benchmark.csv`)

- **103 entries** (92 scored): the first 45 (41 annealed, 4 sintered) and 58 added later by fixed rules (`inclusion_rules.md`), from 14 papers read in full.
- **Elements:** all within Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr.
- **Compiled entries (29):** the compilation of Omprakash et al., arXiv:2611.26866 (2026), Table 1. Entries with processing "Anneal" or "Powder" were taken; each row names the primary reference.
- **Observed labels:** as compiled. "Sec." is an unspecified second phase. The Fazakas et al. (2014) rows were checked against the paper: it anneals for 600 s at 573, 773, 973 and 1173 K, so the compilation's 1073 K and 873 K for HfNbTiVZr are corrected to 1173 K and 973 K.
- **Added to the first version (16)**, nine of them found through the user-supplied as-cast spreadsheet (`../../ml/sheet_review.csv`):
  - **NbTiVZr** at 1073, 1273 and 1473 K, and **CrNbTaTi** at 1473 K (96 h), from Yurchenko et al. (2016) and Gupta et al. (2024), checked in the full text. The NbTiVZr phase that Yurchenko et al. call C15 is Ti-rich (Ti77Nb9V9Zr5 at 1273 K), so it cannot be a ZrV₂-type Laves phase and is scored as "Sec.".
  - **Five V–Ti–Cr–Nb–Mo alloys** at 1473 K (8 h, water quenched), from the full text of Liang et al. (2025). Four are reported as bcc + hcp (+ C14). An hcp phase at 1473 K in alloys with a Mo-equivalent above 40 wt.% is doubtful, so they are scored as "Sec.": any second phase counts.
  - **NbVZr** at 1373 K (72 h, argon), from the accepted manuscript of Li et al. (2021): 28% bcc, 67% C14 and 5% C15 Laves (`../../build/vzr_ternary/`).
  - **NbTiVZr₀.₅ and NbTiVZr₂** at 1473 K, and **NbTiVZr₀.₅, NbTiVZr and NbTiVZr₂** at 973 K (100 h each), from the full text of King et al., Acta Mater. 166 (2019) 435. Their NbTiVZr at 1473 K is single bcc too, like the Yurchenko entry already listed.
  - **HfNbTaTiZr** at 1173 K (1000 h, Ti getter, water quenched), from the accepted manuscript of Poulain et al., Acta Mater. 280 (2024) 120295: single bcc.
- **The 58 later entries** had their labels committed (565386d) before this benchmark was run on them. Every qualifying alloy and temperature of a paper is included.
  Seven of the 50 scored ones are not strictly blind, because RHEA9 had been calculated earlier for the same or nearly the same alloy (HfNbTaTiZr ×3, NbTaTiV, HfMoNbTaTiZr, NbTaTiZr, HfNbTiVZr). The other 43 are blind.
  - **Ta–Ti–Zr** (4 alloys) and **Nb–Ti–Zr** (5 alloys), each at 1473 K (100 h) and at 1273, 1173 and 973 K (1000 h, ice water), with measured compositions and oxygen: Whitfield et al. 2020 and 2021.
  - **Single alloys:** Mo₀.₅NbTa₀.₅TiZr, NbTaTiV, HfNbTaTiZr at 823–1273 K, WTaV, two Ti–V–Cr–Nb–Ta alloys, CrMoNbV at 1373–1673 K, HfMoNbTaTiZr, HfNbTiVZr at 1773 K and NbTaTiZr.
  - Eight of them are excluded, with the reason in the note: mostly leftover dendritic segregation, once a phase driven by oxygen and nitrogen.
  - Read but not entered: NbTaTiV at 1473 K for 168 h (single bcc, Liu et al. 2023), which repeats the Lee et al. entry; and MoNbTaTiZr at 1273 K for 168 h (arXiv:2512.09534), still dendritic, with a compiled entry already scored.
- **Three of the first 45 entries are excluded** from the scores (`exclude = True`), because the observation is probably not the equilibrium state at T:
  - **HfNbTaZr at 2073 K, BCC+HCP:** hcp cannot be stable at 2073 K, so it formed on cooling.
  - **HfNbTiVZr at 973 K, BCC:** 600 s only, and the same paper finds Laves at 1173 K, so 973 K is likely kinetically limited.
  - **NbTiVZr at 1473 K, BCC+Sec.:** Senkov et al. (2013) call it essentially single-phase bcc, with fine intragranular precipitates. King et al. (Data in Brief 24 (2019) 103921) find bcc + hcp after cooling at 2 K/min from the same anneal. The precipitates are therefore likely cooling products. Yurchenko et al. (2016) also report single bcc after 24 h at this temperature.

## Method

`run_annealed.py` uses the screening engine of `../../calphad_screen.py`, with the anneal
temperatures added as report temperatures. It runs seeded repeated equilibria with all RHEA9
phases, so bcc miscibility gaps are found. `score_annealed.py` then makes two checks:
- **Class:** single bcc vs multiphase.
- **Phase type:** each phase named in the observation (Laves, HCP, a second BCC) must be predicted. "Sec." accepts any second phase.

Output: `annealed_rhea9.csv` and `annealed_validation.md`.

## Result (92 scored entries)

| | predicted single BCC | predicted multiphase |
|---|---|---|
| observed single BCC | 49 | 2 |
| observed multiphase | 8 | 33 |

| entries | scored | class accuracy | single-BCC recall | multiphase recall | second-phase type right |
|---|---|---|---|---|---|
| **all** | 92 | **0.89** | 49/51 | 33/41 | 18/41 |
| first 45 entries | 42 | 0.79 | 14/15 | 19/27 | 10/27 |
| **later entries (labels fixed first)** | 50 | **0.98** | 35/36 | 14/14 | 8/14 |
| – Ta–Ti–Zr and Nb–Ti–Zr series | 36 | 0.97 | 26/27 | 9/9 | 6/9 |
| – other alloys | 14 | 1.00 | 9/9 | 5/5 | 2/5 |

How to read it:
- **Strictly blind entries:** 40 of 43 right (0.93; 47 of all 50 later entries) in the first run. The table above is after the Mo–V change (`../../build/mov_check/`), which one of these misses prompted. It corrects CrMoNbV at 1673 K, and that entry no longer counts as blind. The table also includes the Ti–W change (`../../build/tiw_check/`), which turns CrNbTiW into a miss, and the Cr–Nb–V parameter (`../../build/crnbv_ternary/`), which corrects TiVCrNbTa.
- **The later entries are partly easy.** 36 of the 50 are single bcc, so "always bcc" would score 0.72. Most come from two ternaries by one group. Counting each of the 30 alloy systems once gives 0.91.
- **The phase type is the weak point:** the class is often right with the wrong second phase. In three Nb–Ti–Zr entries the missing phase is an oxygen-rich hcp near grain boundaries, which RHEA9 cannot describe.
- For comparison, the as-cast test has a multiphase recall of 0.31, as expected for an equilibrium model.

### Phase compositions (`phase_compositions.py` → `phase_compositions.txt`)

| alloy, T | phase | measured (at.%) | RHEA9 |
|---|---|---|---|
| Ti45Ta25Zr30, 1173 K | Zr-rich bcc | Ta 21, Ti 46, Zr 33 | Ta 20.5, Ti 46.7, Zr 32.7 |
| | Ta-rich bcc | Ta 52, Ti 37, Zr 11 | Ta 58.9, Ti 31.9, Zr 9.2 |
| Ti5Nb40Zr55, 973 K | Zr-rich bcc | Nb 28.6, Ti 4.3, Zr 67.1 | Nb 24.5, Ti 6.0, Zr 69.5 |
| | Nb-rich bcc | Nb 82.7, Ti 4.8, Zr 12.5 | Nb 86.7, Ti 2.2, Zr 11.1 |
| CrMoNbV, 1473 K | | bcc + C15 (Cr 46, Nb 31) | **wrong:** bcc (Cr, V) + bcc (Mo, Nb) |

Both ternary gaps are slightly too wide in RHEA9 (by 2–7 at.%), and none of these data were used in the database.

### Misses

- **First 45 entries** (unchanged): HfNbTaTiZr at 1173 K gets a false second phase, 19 % of a (Nb,Ta)-rich bcc (solvus 1208 K; 1288 K before the Hf–Nb change, `../../build/hfnbtatizr_split/`).
  The eight missed second phases are four doubtful Liang entries, NbTiV2Zr, HfNbTiVZr, NbTiVZr at 1273 K, and CrNbTiW at 1673 K (solvus 1651 K, since the Ti–W change).
- **Later entries, one miss left of three (all blind):**
  - **Ti5Nb56Zr39, 1173 K:** the bcc gap is predicted to close at 1185 K, 12 K too high.
  - **TiVCrNbTa, 1473 K (corrected):** about 34 % C15 is measured. RHEA9 formed C15 only below 1451 K; with the Cr–Nb–V parameter it does so below 1558 K.
  - **CrMoNbV, 1673 K (corrected):** measured single bcc. RHEA9 split it into two bcc phases below 1685 K with the old Mo–V binary; now below 1508 K.
    At 1373 and 1473 K it still gives bcc + bcc instead of bcc + C15 (class right, phase wrong): C15 is about 1 kJ/mol short of stable (4 before the Cr–Nb–V parameter).
- **V–Zr:** the change of `../../build/vzr_ternary/` fixed the class of five of the first 45 entries (accuracy 0.69 → 0.81). The type is right in only one of them (NbVZr), because the Zr-rich phase is reported as hcp;
  that hcp cannot be a metal-only equilibrium phase (`../../build/hcp_nbtivzr/`).

Details for the first 45 entries:

**Correct, including the phase:**
- **Cr-rich alloys (20 at.% or more) with a second phase:** CrMoTaTi, CrNbTaTi at 1673 and 1473 K, Cr3NbTiZr, CrNbTiZr, CrNbTiVZr, CrHfNbTiZr and the sintered CrMoNbTiW. All get C15.
- **MoNbTaTiZr (BCC+BCC at 1273 K).**
- **The single-bcc alloys:** HfNbTaTi, HfNbTiZr, HfMoNbTiZr, HfNbTaTiZr at 1473 K, NbTiVZr at 1473 K, V5Ti40Cr5Nb35Mo15, MoNbTaTi, NbTaTiW, MoNbTaTiW and CrMoNbTi. The CrMoNbTi solvus is 1580 K, 93 K below its 1673 K anneal (1636 K before the Cr–Ti swap to Flores 2024, `build/crti_check/`).

**Misses** (Laves or hcp phases that RHEA9 does not form):

| entry | observed | RHEA9 | diagnosis (`../../build/laves_v/`) |
|---|---|---|---|
| CrNbTiW, 1673 K | BCC + unidentified second phase | BCC (solvus 1651 K, C15) | borderline: 22 K below the anneal. It was 5 K above it, with a second bcc, before the Ti–W change (`../../build/tiw_check/`) |
| NbTiV2Zr, 1473 K | 2BCC + Sec. | BCC (solvus 1298 K, second bcc) | C15 (≈ZrV₂) short by 1.9 kJ/mol (5.0 before the V–Zr change) |
| NbTiVZr, 1273 K | BCC (Nb–V-rich) + HCP (Zr-rich) + Ti-rich fcc | BCC (solvus 1163 K, second bcc) | the separation is short by 1.6–1.9 kJ/mol; not a V-Laves case |
| NbTiVZr at 1073 and 973 K, NbTiVZr₀.₅ and NbTiVZr₂ at 973 K | BCC + HCP (+ C15 at 973 K, except NbTiVZr₀.₅) | BCC + BCC (+ C15 in NbTiVZr₂) | class right. The reported hcp lies above its transus, so it is probably due to oxygen or cooling (`../../build/hcp_nbtivzr/`). C15 is missed in NbTiVZr |
| V10Ti35Cr5Nb35Mo15, V15Ti30Cr5Nb35Mo15, V15Ti35Cr5Nb30Mo15, V5Ti35Cr5Nb40Mo15, 1473 K | BCC + HCP (+ C14 in the first three) | BCC (solvus 1033–1095 K) | doubtful observation: the paper describes the hcp and Laves as partly dissolved after 8 h, and its lattice parameters do not fit the alloy (bcc a = 3.05 Å, against about 3.21 Å by Vegard) |
| HfNbTiVZr, 1173 K (600 s) | BCC + Laves | BCC (solvus 1042 K, second bcc) | C15 (≈(Hf,Zr)V₂) short by 1.5 kJ/mol (2.8 before the V–Zr change) |
| CrTaVW, Cr24Ta24Ti4V24W24, Cr23Ta23Ti7V23W23 (sintered 1773 K) | BCC + Laves | BCC + BCC | C15 ((Cr,V)₂Ta) short by 3.2–4.0 kJ/mol; class right, phase wrong |
| HfNbTaTiZr, 1073 K (nanocrystalline) | BCC + HCP | BCC + BCC | hcp appears only lower (773 K: BCC + HCP, matching apart from the second bcc) |

## What this says about the as-cast misses (TASKS.md item 3)

- **CrNbTaTi** depends on the casting. Coury et al. (2018) report bcc as cast and bcc + Laves after 1673 K; Gupta et al. (2024) find Cr₂Nb Laves (C15) already as cast, with two bcc phases, and Laves after every heat treatment. RHEA9 predicts 16% C15 at 1673 K and 27% at 1473 K. No Cr–Nb–Ti ternary is needed for it.
- **Hf–Ta–Ti–Zr with 12–17% Ta** (as-cast BCC+HCP, Huang et al., Adv. Mater. 2017) are metastability-engineered alloys: the hcp is martensite. That is outside equilibrium CALPHAD, so no Hf–Ti–Zr–Ta ternary is indicated.
- **The V-Laves alloys** (HfNbTiVZr and NbTiV2Zr, annealed) are the real thermodynamic gap. The as-cast "Laves" of HfNbTiVZr is an unknown metastable phase (Fazakas 2014; `../curation/`). The binaries ZrV₂ and HfV₂ are right. The V:Nb and V:Ti endmembers cannot close the gap without creating Laves phases in binary V–Nb and V–Ti. The Nb–V–Zr and Ti–V–Zr descriptions (`../../build/vzr_ternary/`) reduced it from 5.0 to 1.9 and from 2.8 to 1.4 kJ/mol. Hf–Nb–V and Hf–V–Zr are still extrapolated.
- **W-containing Laves alloys** (sintered CrTaVW family) need W solubility in the Laves phase. The as-cast HfNbTaTiWZr and HfMoNbTaTiWZr are two disordered bcc phases, not Laves (Wang et al. 2019; `../curation/`), and RHEA9 predicts bcc + bcc for them. All W endmembers except Hf–W are the +60 kJ/mol estimates (TASKS.md item 4).

## Limits

- Anneal times and cooling rates are not in the compilation. Some second phases may have formed on cooling, as in the excluded NbTiVZr entry.
- "Sec." hides the phase identity in 4 compiled entries, and is used on purpose for the 4 doubtful Liang entries.
- CrNbTaTi was still dendritic after 96 h at 1473 K (Gupta), and the NbTiVZr anneals may be contaminated by oxygen or nitrogen (Yurchenko).
- Oxygen can create hcp and a second bcc in these alloys (Poulain et al. 2024). The oxygen content is unknown for most entries, including HfNbTaTiZr at 1073 and 773 K.
- The labels of the compiled entries were not rechecked against every primary paper.
- The solvus values are read out to a few K, and to about 20 K where the alloy is close to the top of a bcc gap (HfMoNbTiZr: 1177 or 1198 K). The predicted phases do not change.
- There is still little annealed data with Mo + V, with W, or with Hf + V. Not reachable here: HfₓTi₁₋ₓNbVZr after a month at 873 K (Metals 13 (2023) 343) and HfNbTiZr after 100 h at 673–1173 K (Cao et al.).

**Check for local minima (2026-12-24, `check_minimum.py`):** every third alloy (35) was recalculated with an independent procedure (several samplings, lowest Gibbs energy). 34 phase sets agree. For HfNbTaTiZr at
973 K the stored result (2 bcc + hcp) has the lower energy by 17 J/mol, so it stands; the new procedure had missed hcp and was tightened. No stored result had to be changed.
