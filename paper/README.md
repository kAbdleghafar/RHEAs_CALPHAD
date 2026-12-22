# Paper draft

**Status:** first draft for a journal such as *Calphad*. Introduction, methods, validation and discussion are written; abstract and conclusions are plans.

| File | Content |
|---|---|
| `manuscript.md` | The text (Markdown, citations as `[@key]`; pandoc turns them into numbers [1], [2], … in order of appearance). Open points are marked **[check]**. |
| `references.bib` | References. The journal articles were matched to their Crossref records, except Huang and Selleby (1997), which has none that we found. |
| `elsevier-with-titles.csl` | Numbered citation style used by *Calphad*, from the Citation Style Language project (CC BY-SA 3.0). |
| `make_figures.py`, `figures/` | The three figures, drawn from the result files. |
| `check_numbers.py`, `numbers.txt` | Recomputes the main scores from the result files. |

```
python make_figures.py
python check_numbers.py > numbers.txt
pandoc manuscript.md --citeproc -o manuscript.docx      # Word version; not stored here
```

**To do**

- Authors, affiliations, contributions, funding, competing interests, and the declaration on generative AI.
- Repeat the sensitivity test of the estimated Laves endmembers with the final database.
- Title of Nikitin and Mikheyev (1971), the title of Huang and Selleby (1997), and the COST 507 report details of Saunders and of Zeng et al. (1998).
- Tag a version and add a DOI for the data.
- Optional: more published CALPHAD calculations of the same alloys to compare with. The authors have no access to Thermo-Calc, so the paper does not rely on it.
