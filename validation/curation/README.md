# Curation of the as-cast labels

This folder curates the labels of the 62 as-cast alloys in `../mpea_ascast_9el.csv`. That file
is the as-cast benchmark of RHEA9 (`../ascast_validation.md`) and the planned training target of
the ML model (TASKS item 11).

The work had two parts:
- every observation was traced to its paper (DOI);
- the labels were checked against the papers where they could be reached.

## Files

| File | Content |
|---|---|
| `crosscheck.py` | Builds one row per observation (alloy, paper) from the MPEA dataset. It compares each alloy against the Peivaste compilation and the LLM-extracted set. |
| `metadata.py` | Gets the title, journal, year and open-access link of each DOI from Crossref and OpenAlex. |
| `overrides.csv` | Labels checked against the papers: the curated label, a status and the evidence. |
| `apply_curation.py` | Applies the overrides and writes the alloy labels back to `../mpea_ascast_9el*.csv`. |
| `phase_compositions.py` | Measured dendrite and interdendrite compositions of three bcc + bcc alloys vs. the RHEA9 tie-lines → `out/phase_compositions.csv`. |
| `out/entries.csv` | 86 observations of the 62 alloys from 36 papers, all with a DOI. |
| `out/entries_curated.csv` | The same rows plus two observations added from papers (88), with the curated label, its status and the evidence. |
| `out/crosscheck.csv`, `out/flags.csv` | Labels of each alloy in each source; the 34 alloys where another source disagrees. |
| `out/papers.csv` | Metadata of the 36 papers; 13 are open access. |

Run in this order:
```
python crosscheck.py && python metadata.py && python apply_curation.py
python ../compare_ascast.py ../mpea_ascast_9el_calphad.csv ../ascast_validation.md
python phase_compositions.py
```

## Method

1. **Sources.**
   - The MPEA dataset, as-cast route only, is the primary source: it is curated by hand and
     gives a DOI for every row.
   - Two compilations were used only to find suspect labels:
     - the Peivaste compilation, which merges Couzinié 2018, Gorsse 2018 and smaller sets;
     - the LLM-extracted set of Vladimirchizh et al.
     Most of their disagreements (34 alloys) are noise: they mix processing states, and the
     LLM set lists amorphous films and powders. Restricted to the curated compilations
     (Couzinié, Gorsse), three disputes remain. They are resolved below.
2. **Checks against the papers.**
   - 20 alloys were checked:
     - using open-access full texts (MDPI, the OSTI accepted manuscript, arXiv versions),
       abstracts and titles;
     - using five Elsevier full texts supplied by the user (Fazakas 2014, Guo 2016, Todai 2017,
       Wang & Xu 2017, Wang 2019). The PDFs are not stored in the repository.
   - Elsevier pages and abstracts could not be read from this environment, so the other
     Elsevier papers are not checked.
3. **Labels.**
   - Each checked observation gets one of four statuses:
     - `confirmed`: the paper supports the MPEA label;
     - `corrected`: the paper contradicts it, and the curated label replaces it;
     - `disputed`: the evidence conflicts, and the paper itself could not be read (none left);
     - `added`: an observation from a paper that the MPEA dataset does not list.
   - The curated label can say how a phase formed: `(martensite)`, `(segregation)` or
     `(metastable)`. This is for the paper and the ML model; the class ignores it.
4. **Alloy class.**
   - It is the majority over the alloy's observations. Disputed observations vote only if all
     of the alloy's observations are disputed. A tie counts as multiphase.
   - `observed_class` holds the curated class and `observed_class_mpea` the original one.
   - `curation_status` is the alloy's status:
     - `conflict`: the voting observations disagree;
     - otherwise the strongest status among its observations: disputed > corrected >
       confirmed > unverified.

## Results

42 alloys are unverified, 10 confirmed and 8 corrected; 2 are in conflict between papers. Six
alloys change class:
- NbTaTiZr: single BCC → BCC + BCC (in conflict: one paper finds two bcc phases, another one);
- CrNbTaTi: single BCC → BCC + HCP (in conflict: one paper reports single bcc, another bcc + hcp;
  the tie rule makes it multiphase);
- HfTiZr: other → single HCP;
- HfNbTiVZr: BCC + Laves → BCC + other (an unknown metastable phase);
- HfNbTaTiWZr and HfMoNbTaTiWZr: BCC + Laves → BCC + BCC.

| Alloy | MPEA label | Curated | Status | Evidence |
|---|---|---|---|---|
| HfNbTaZr | BCC | BCC | confirmed | Maiti & Steurer 2016 (arXiv:1510.09047): bcc after arc melting; hcp appears only after 4 days at 1800 °C. Couzinié's BCC+HCP is the annealed state. |
| NbTaTiVW | BCC | BCC | confirmed | Yao et al. 2016, abstract: single bcc as cast. Gorsse's BCC+HCP is not supported. |
| Hf–Ta–Ti–Zr, 12–17% Ta (3 alloys) | BCC+HCP | BCC+HCP (martensite) | confirmed | Huang et al. 2017 (OSTI 1364323): the hcp forms by a diffusionless bcc → hcp transformation, without partitioning. |
| TaTiZr, Nb0.375Ta0.25Ti0.25Zr0.125, Nb0.125Ta0.25Ti0.25Zr0.375 | BCC+Sec. | BCC+BCC (segregation)+Sec. | corrected | Entropy 21 (2019) 114 (open access): as cast, no heat treatment. Two or three bcc phases with slightly different lattice parameters from microsegregation, plus Ta-rich grain-boundary precipitates. |
| NbTaTiZr | BCC | BCC+BCC (segregation) | corrected | Same paper. MPEA labels this alloy single BCC, which is inconsistent with its TaTiZr entry from the same paper. |
| NbTaTiZr | (not in MPEA) | BCC | added | Todai et al. 2017 (Scripta Mater. 129, 65): arc-melted, as cast; XRD shows one bcc (a = 0.332 nm). The alloy is therefore in conflict; the tie rule keeps it multiphase. The two bcc phases of the Entropy paper have close lattice parameters, so the XRD resolution may explain the difference. |
| CrNbTaTi | (not in MPEA) | BCC+HCP | added | Gupta et al. 2024 (J. Appl. Phys. 136, 054901), abstract only: EBSD shows bcc dendrites and an hcp interdendritic phase as cast. Cr₂Nb and Cr₂Ti Laves are reported with the heat treatments; the abstract leaves open whether the as-cast alloy has them too. Coury et al. 2018 (MPEA) report single bcc, so the alloy is in conflict. |
| HfNbTaTiZr, NbTiZr, NbTaTi | BCC | BCC | confirmed | Entropy 21 (2019) 114: single bcc. |
| MoNbTaTiZr | BCC+BCC (2 papers) | BCC+BCC (segregation) | confirmed | Todai et al. 2017 and Wang & Xu 2017 (Mater. Sci. Eng. C 73, 80): Ta–Mo–Nb-rich dendrites and a Ti–Zr-rich interdendritic bcc (about 30%); no ω, B2 or intermetallics. The same two bcc phases persist after 168 h at 1273 K (Todai). |
| CrHfNbTiZr | BCC+Laves | BCC+Laves | confirmed | Fazakas et al. 2014 (full text): bcc + Cr2Nb + Cr2Hf (C15) as cast, unchanged after 600 s at 573–1173 K. |
| HfNbTiVZr | BCC+Laves | BCC+Sec. (metastable) | corrected | Fazakas et al. 2014 (full text): as cast bcc + an unknown phase ("BCC + u") that dissolves within 600 s at 573 K; single bcc after 600 s at 573–973 K. The C15 HfV₂ Laves appears only after 600 s at 1173 K. |
| HfMoNb2Ti2Zr2 | BCC+Sec. in one paper, BCC in another | BCC | corrected | Guo et al. 2016 (full text): the Si-free base alloy is single bcc with a homogeneous element distribution; M5Si3 forms only with Si. Agrees with the same group's carbide paper (10.1016/j.intermet.2015.09.011). |
| HfNbTaTiWZr, HfMoNbTaTiWZr | BCC+Laves | BCC+BCC (segregation) | corrected | Wang et al. 2019 (J. Alloys Compd. 803, 778): as cast, two disordered bcc phases (W–Ta–Nb-rich dendrites, Hf–Zr–Ti-rich interdendrites; XRD, TEM). No Laves phase as cast. |
| HfTiZr | Other | HCP | corrected | The paper's title is "…HCP-structured high-entropy alloys". |

The DOIs of all 88 observations are in `out/entries_curated.csv`.

## What this means for the benchmark

With the curated labels (`../ascast_validation.md`):
- accuracy is 0.84, single-BCC recall 1.00 and multiphase recall 0.29;
- the ROC AUC of T_solvus/T_solidus is 0.74 (0.71 with the MPEA labels);
- the confusion matrix is 48|0 / 10|4.

**CrNbTaTi alone makes the difference from the previous 0.82, 0.70 and 48|1 / 10|3.** Its new class
rests on an abstract and on the tie rule, and RHEA9 predicts C15 where the abstract names hcp, so it
is weak evidence for the database. The earlier numbers are the conservative ones.

The single-vs-multiphase scores did not move with the second round of checks, but what the
errors mean did:
- Three of the 4 multiphase alloys RHEA9 detects have the right second phase (not CrNbTaTi, above). CrHfNbTiZr has
  Laves; the two W alloys have bcc + bcc, which RHEA9 predicts from the solidus. Before, the W
  alloys counted as Laves that RHEA9 missed.
- Each of the 10 misses has a documented non-equilibrium origin:
  - martensitic hcp: the 3 Hf–Ta–Ti–Zr alloys and HfTiZr;
  - solidification segregation, bcc + bcc: NbTaTiZr, TaTiZr and its two variants, and
    MoNbTaTiZr;
  - a metastable phase: HfNbTiVZr.
- In each of these alloys RHEA9 predicts a second phase (hcp, a second bcc, or for HfNbTiVZr a
  second bcc below 1011 K) only below the single-bcc window.
- No as-cast observation is left that shows a V- or W-Laves phase RHEA9 misses. The V-Laves
  gap (TASKS item 3) rests on the annealed data alone: NbTiV2Zr at 1473 K, HfNbTiVZr at
  1173 K and NbTiVZr at 1073 and 1273 K.

As-cast labels therefore measure the solidification path, not only equilibrium. For the ML
model, the mechanism tags (`martensite`, `segregation`, `metastable`) separate these cases from
equilibrium second phases.

## Phase compositions of the bcc + bcc alloys

`phase_compositions.py` compares the measured dendrite and interdendrite compositions with the
RHEA9 tie-line at the nominal composition. The partition ratio is K = c(dendrite) /
c(interdendrite), shown here with the RHEA9 values at two temperatures.

| Alloy | Source | Ti | Zr | Hf | Nb | Ta | Mo | W | f(interdendrite) |
|---|---|---|---|---|---|---|---|---|---|
| MoNbTaTiZr | Todai 2017, as cast (WDS) | 0.63 | 0.21 | – | 1.65 | 4.0 | 1.75 | – | – |
| MoNbTaTiZr | Wang & Xu 2017, as cast (EDX) | 0.62 | 0.23 | – | 1.67 | 3.9 | 1.85 | – | about 0.3 (XRD) |
| MoNbTaTiZr | RHEA9, 1473 K | 0.79 | 0.36 | – | 1.84 | 2.6 | 2.29 | – | 0.11 |
| MoNbTaTiZr | RHEA9, 1273 K | 0.64 | 0.16 | – | 3.03 | 6.0 | 4.49 | – | 0.24 |
| HfNbTaTiWZr | Wang 2019, as cast (EDX) | 0.41 | 0.20 | 0.38 | 1.77 | 1.76 | – | 3.6 | – |
| HfNbTaTiWZr | RHEA9, 1873 K | 0.30 | 0.13 | 0.20 | 2.16 | 3.45 | – | 8.2 | 0.56 |
| HfMoNbTaTiWZr | Wang 2019, as cast (EDX) | 0.67 | 0.32 | 0.57 | 1.30 | 1.39 | 1.05 | 3.2 | – |
| HfMoNbTaTiWZr | RHEA9, 1873 K | 0.53 | 0.31 | 0.43 | 1.68 | 2.27 | 1.28 | 3.4 | 0.46 |

- **The partitioning has the right direction and order for every element.** Ta, Mo and Nb go to
  the dendrite and Ti and Zr to the interdendrite in MoNbTaTiZr. W, Ta and Nb go to the
  dendrite and Ti, Hf and Zr to the interdendrite in the W alloys, with Mo close to even.
- **MoNbTaTiZr:**
  - Ti, Zr and Ta lie between the RHEA9 tie-lines at 1473 and 1273 K.
  - Nb and Mo partition less than RHEA9 predicts.
  - Todai finds the same two phases and a similar element distribution after 168 h at
    1273 K. There RHEA9 gives an interdendrite fraction of 0.24, against about 0.3 measured
    as cast.
- **W alloys:** RHEA9 partitions more strongly than measured, even at 1873 K (180 K below the
  solidus). The as-cast dendrites need not have reached equilibrium. The paper's own CALPHAD
  calculation (TCHEA1) opens the bcc gap of HfNbTaTiWZr at 2013 K; RHEA9 opens it at the
  solidus, 2052 K.

A Scheil (solidification-path) simulation with RHEA9 (`../../ml/scheil.py`) is closer to the
as-cast state. For MoNbTaTiZr its first solid (Ti 11, Zr 6, Nb 26, Ta 31, Mo 26 at.%) and last
30 % of solid (Ti 30, Zr 44, Nb 10, Ta 6, Mo 10) bracket the measured dendrite and interdendrite
compositions closely. In the W alloys, without back-diffusion, it overstates the segregation.

## Limits and worklist

- 42 alloys rest on the MPEA label alone. Most of their papers are Elsevier papers whose text
  could not be reached here.
- NbTaTiZr and CrNbTaTi are each in conflict between two papers. For NbTaTiZr, Nguyen et al. 2018
  (10.1016/j.intermet.2018.07.008) is listed as single bcc in the user spreadsheet, but the paper
  could not be read, so it does not vote. The full text of that paper and of Gupta et al. 2024 would
  settle both.
- The five user-supplied papers settled the earlier worklist: the HfNbTiVZr and HfMoNb2Ti2Zr2
  disputes, the MoNbTaTiZr mechanism, and the W alloys' phases.

To add a check, put a row in `overrides.csv` and rerun `apply_curation.py` and
`../compare_ascast.py`. A row needs the composition, the DOI of the observation, the curated
label, the status and the evidence. A row with status `added` is a new observation.
