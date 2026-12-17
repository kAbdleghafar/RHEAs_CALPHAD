# Feasibility: training data for an as-cast phase classifier

Question: how many experimentally characterised, as-cast refractory alloys could a
CALPHAD-informed ML model use? It depends on which elements the open database covers.

Element sets: **6 el** = Ti-Zr-Hf-Nb-Ta-Mo (current RHEA6-SGTE);
**9 el** = 6 el + V, W, Cr; **9 el + Al**.
An alloy counts only if *all* of its elements are in the set.
"Unique alloy" = composition normalised to atomic fractions and rounded to 0.001.

## Sources checked

| source | licence | size | processing route recorded? | phase labels | verdict |
|---|---|---|---|---|---|
| Borg et al., Sci. Data 7, 430 (2020), [MPEA_dataset](https://github.com/CitrineInformatics/MPEA_dataset) (includes Couzinié 2018 and Gorsse 2018) | Apache-2.0 | 1,545 test rows; 392 unique as-cast alloys | yes (CAST / ANNEAL / WROUGHT / ...) | fine (BCC, BCC+Laves, BCC+B2, BCC+HCP, ...) | best quality, but only alloys with mechanical tests |
| Peivaste et al., Sci. Rep. 13, 22556 (2023), [ML_HEAs_Phase_Dataset](https://github.com/Iman-Peivaste/ML_HEAs_Phase_Dataset) (merges about 20 earlier compilations) | CC BY 4.0 | 10,422 records; 4,203 unique alloys | **no**, and no DOI per record | coarse (BCC / IM / BCC+IM / AM ...) | large, but labels too coarse to tell Laves from B2 |
| [Vladimirchizh/hea_database](https://github.com/Vladimirchizh/hea_database) | CC BY 4.0 | 10,613 experimental records; DOI per record | free text | free text | **LLM-extracted**: a 25-entry spot check of non-BCC labels found about half unusable (films, powders, hydrides, heat-treated samples recorded as cast, invented details). Use as a list of papers to curate, not as labels. |
| YYG7/HEA-Phase-Prediction | none | 675 | – | – | features only, no compositions: unusable |

## Counts

### MPEA dataset, as-cast only (`count_mpea.py` → `out/mpea_counts.md`)

| element set | unique alloys | entries | papers | single BCC |
|---|---|---|---|---|
| 6 el | 29 | 46 | 24 | 72% |
| 9 el | 62 | 86 | 36 | 81% |
| 9 el + Al | 84 | 109 | 40 | 80% |

Annealed alloys inside 9 el + Al: 51 unique (16 papers). That's a small but useful
*equilibrium* benchmark for validating the database itself.

### All sources combined (`union_counts.py` → `out/union_counts.md`)

| element set | curated sources (MPEA-cast ∪ Peivaste) | multiphase in any source | + LLM-extracted leads (melt/cast, no heat-treatment keyword) | multiphase in any source |
|---|---|---|---|---|
| 6 el | 73 | 22 | 122 | 42 |
| 9 el | 196 | 60 | 407 | 142 |
| 9 el + Al | 299 | 120 | 632 | 282 |

The multiphase counts are upper bounds: an alloy counts as multiphase if *any* source
says so. Counted per alloy using the majority label, the share is about 10–30%.
The leads cover 120 (curated) to 235 (LLM) distinct element systems.
333 of the 632 compositions appear *only* in the LLM-extracted set. Those are mostly papers from 2020 or later,
which the curated compilations predate. They come from 397 papers (308 for 9 el).

### Fine-grained classes (MPEA cast + LLM leads, 9 el + Al)
| class | MPEA cast (84 alloys) | LLM leads, melt/cast (438 alloys, unverified) |
|---|---|---|
| single BCC | 67 | 266 |
| BCC + Laves | 4 | 46 |
| B2-containing | 3 | 25 |
| HCP-containing | 3 | 22 |
| BCC + BCC | 1 | 1 |

Peivaste lumps all the non-BCC classes into "IM". BCC + BCC (the miscibility gap that
CALPHAD predicts for HfNbTaTiZr) is almost never reported as-cast, so it can't be a class.

## Conclusions

1. **6 elements: not feasible.** About 70 curated alloys, about 20 of them multiphase. That is
   too few for anything but a sanity check, so the ML idea depends on extending the database.
2. **9 elements: borderline.** About 200 curated alloys, rising to about 400 after curation.
   That would support a **binary** classifier (single BCC vs. multiphase) with
   grouped cross-validation, but not a fine-grained multi-class one.
3. **9 elements + Al: feasible for binary or 3-class.** About 300 curated, about 600 after
   curation, with roughly 100–280 multiphase. Al adds the B2 class, but Al-containing
   ternaries are the least covered by open CALPHAD assessments.
4. **Curation is unavoidable** whichever set is chosen. Processing route and fine
   phase labels have to be checked against the papers (about 300–400), mainly the
   post-2020 ones. The curated set is itself publishable (a *Scientific Data*-type
   dataset), and it doubles as the experimental benchmark for the database.
5. **Class imbalance**: single BCC is 60–90% of every subset. Report balanced
   accuracy / MCC against a majority-class baseline and against CALPHAD alone.

## Reproduce

```
python count_mpea.py  MPEA_dataset.csv out
python count_other.py Dataset_HEAs.xlsx database_of_HEAs.csv out
python union_counts.py MPEA_dataset.csv Dataset_HEAs.xlsx database_of_HEAs.csv out
```
`out/` also holds the in-scope entry lists (`mpea_in_scope_entries.csv`,
`union_in_scope_compositions.csv`) as starting points for curation.

## Licence of the files in `out/`

The CSV lists in `out/` are derived from third-party data: alloy compositions and phase labels
taken from the MPEA dataset (Borg et al. 2020, Apache-2.0), the Peivaste et al. 2023 dataset
(CC BY 4.0) and Vladimirchizh/hea_database (CC BY 4.0). They keep those licences and need
attribution to those sources. Changes: records were filtered by element set and processing
route, compositions were normalised to atomic fractions, and phase labels were grouped into classes.
The source datasets themselves are not redistributed here.
