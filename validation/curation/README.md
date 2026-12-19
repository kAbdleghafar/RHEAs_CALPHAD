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
| `out/entries.csv` | 86 observations of the 62 alloys from 36 papers, all with a DOI. |
| `out/entries_curated.csv` | The same rows with the curated label, its status and the evidence. |
| `out/crosscheck.csv`, `out/flags.csv` | Labels of each alloy in each source; the 34 alloys where another source disagrees. |
| `out/papers.csv` | Metadata of the 36 papers; 13 are open access. |

Run in this order:
```
python crosscheck.py && python metadata.py && python apply_curation.py && python ../compare_ascast.py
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
   - 16 alloys were checked using open-access full texts (MDPI, the OSTI accepted manuscript,
     arXiv versions), abstracts and titles.
   - Elsevier pages and abstracts could not be read from this environment, so most Elsevier
     papers are not checked.
3. **Labels.**
   - Each checked observation gets one of three statuses:
     - `confirmed`: the paper supports the MPEA label;
     - `corrected`: the paper contradicts it, and the curated label replaces it;
     - `disputed`: the evidence conflicts, and the paper itself could not be read.
   - The curated label can say how a phase formed: `(martensite)` or `(segregation)`. This is
     for the paper and the ML model; the class ignores it.
4. **Alloy class.**
   - It is the majority over the alloy's observations. Disputed observations vote only if all
     of the alloy's observations are disputed. A tie counts as multiphase.
   - `observed_class` holds the curated class and `observed_class_mpea` the original one.
   - `curation_status` is the alloy's status:
     - `conflict`: the voting observations disagree; there are none now;
     - otherwise the strongest status among its observations: disputed > corrected >
       confirmed > unverified.

## Results

46 alloys are unverified, 9 confirmed, 5 corrected and 2 disputed. The class of two alloys
changes:
- NbTaTiZr: single BCC → BCC + BCC;
- HfTiZr: other → single HCP.

| Alloy | MPEA label | Curated | Status | Evidence |
|---|---|---|---|---|
| HfNbTaZr | BCC | BCC | confirmed | Maiti & Steurer 2016 (arXiv:1510.09047): bcc after arc melting; hcp appears only after 4 days at 1800 °C. Couzinié's BCC+HCP is the annealed state. |
| NbTaTiVW | BCC | BCC | confirmed | Yao et al. 2016, abstract: single bcc as cast. Gorsse's BCC+HCP is not supported. |
| Hf–Ta–Ti–Zr, 12–17% Ta (3 alloys) | BCC+HCP | BCC+HCP (martensite) | confirmed | Huang et al. 2017 (OSTI 1364323): the hcp forms by a diffusionless bcc → hcp transformation, without partitioning. |
| TaTiZr, Nb0.375Ta0.25Ti0.25Zr0.125, Nb0.125Ta0.25Ti0.25Zr0.375 | BCC+Sec. | BCC+BCC (segregation)+Sec. | corrected | Entropy 21 (2019) 114 (open access): as cast, no heat treatment. Two or three bcc phases with slightly different lattice parameters from microsegregation, plus Ta-rich grain-boundary precipitates. |
| NbTaTiZr | BCC | BCC+BCC (segregation) | corrected | Same paper. MPEA labels this alloy single BCC, which is inconsistent with its TaTiZr entry from the same paper. |
| HfNbTaTiZr, NbTiZr, NbTaTi | BCC | BCC | confirmed | Same paper: single bcc. |
| CrHfNbTiZr | BCC+Laves | BCC+Laves | confirmed | Fazakas et al. 2014, abstract (search index): Cr2Nb and Cr2Hf in the bcc matrix. |
| HfNbTiVZr | BCC+Laves | BCC+Laves | **disputed** | The same abstract calls the V alloy "mainly bcc" and names Laves only for the Cr alloy. Feuerbacher et al. 2018 (arXiv:1803.07798) find single bcc after homogenisation. |
| HfMoNb2Ti2Zr2 | BCC+Sec. in one paper, BCC in another | unchanged | **disputed** | The BCC+Sec. label is the Si-free reference alloy of an M5Si3-composite paper (10.1016/j.jallcom.2015.11.091). The same group's carbide paper (10.1016/j.intermet.2015.09.011) reports single BCC. The class stays single BCC. |
| HfTiZr | Other | HCP | corrected | The paper's title is "…HCP-structured high-entropy alloys". |

The DOIs of all 86 observations are in `out/entries_curated.csv`.

## What this means for the benchmark

With the curated labels (`../ascast_validation.md`):
- accuracy is 0.82, single-BCC recall 0.98 and multiphase recall 0.23;
- the ROC AUC of T_solvus/T_solidus is 0.70 (0.71 with the MPEA labels);
- the confusion matrix is 48|1 / 10|3.

The curation made the six-element misses clearer:
- 9 of the 10 missed multiphase alloys contain phases that formed on cooling:
  - martensitic hcp: the 3 Hf–Ta–Ti–Zr alloys and HfTiZr;
  - segregation bcc + bcc: NbTaTiZr, TaTiZr and its two variants, and MoNbTaTiZr. The
    mechanism in MoNbTaTiZr is not yet checked against its papers.
- In each of these alloys RHEA9 predicts the matching phase (hcp or a second bcc) below the
  single-bcc window. The disagreement comes from the as-cast state, not from the database.
- The tenth miss is HfNbTiVZr, and its Laves label is disputed. If the label is wrong, no
  as-cast observation is left in conflict with the V-Laves description (TASKS item 3).

As-cast labels therefore measure the solidification path, not only equilibrium. For the ML
model, the mechanism tag (`martensite`, `segregation`) separates these cases from equilibrium
second phases.

## Limits and worklist

- 46 alloys rest on the MPEA label alone. Most of their papers are Elsevier papers whose text
  could not be reached here.
- These papers would settle the open points. They need a browser or institutional access:

| Paper | Question |
|---|---|
| Fazakas et al., Int. J. Refract. Met. Hard Mater. 2014, 10.1016/j.ijrmhm.2014.07.009 | Does as-cast HfNbTiVZr contain Laves? |
| Guo et al., J. Alloys Compd. 2016, 10.1016/j.jallcom.2015.11.091 | What is the second phase of the Si-free HfMoNb2Ti2Zr2? |
| Scripta Mater. 2017, 10.1016/j.scriptamat.2016.10.028; Mater. Sci. Eng. C 2017, 10.1016/j.msec.2016.12.057 | Are the two bcc phases of MoNbTaTiZr dendrite and interdendrite? |
| J. Alloys Compd. 2019, 10.1016/j.jallcom.2019.06.138 | As-cast Laves in the W-containing alloys. |

To add a check, put a row in `overrides.csv` and rerun `apply_curation.py` and
`../compare_ascast.py`. A row needs the composition, the DOI of the observation, the curated
label, the status and the evidence.
