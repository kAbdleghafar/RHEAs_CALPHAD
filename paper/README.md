# Paper draft

**Status:** first draft for a journal such as *Calphad*. All sections are written; the declarations and the points below are open.

| File | Content |
|---|---|
| `manuscript.md` | The text (Markdown, citations as `[@key]`; pandoc turns them into numbers [1], [2], … in order of appearance). Open points are marked **[check]**. |
| `references.bib` | References. The journal articles were matched to their Crossref records, except Huang and Selleby (1997) and Mikheev and Belousov (1961; cited after DMIC Report 183, original not seen), which have none that we found. |
| `elsevier-with-titles.csl` | Numbered citation style used by *Calphad*, from the Citation Style Language project (CC BY-SA 3.0). |
| `make_figures.py`, `figures/` | The six figures, drawn from the result files. |
| `check_numbers.py`, `numbers.txt` | Recomputes the main scores from the result files. |

```
python make_figures.py
python check_numbers.py > numbers.txt
pandoc manuscript.md --citeproc -o manuscript.docx      # Word version; not stored here
```

**To do**

- Authors, affiliations, contributions, funding, competing interests, and the declaration on generative AI.
- Title of Nikitin and Mikheyev (1971), the title of Huang and Selleby (1997), and the COST 507 report details of Saunders and of Zeng et al. (1998).
- The repository is public since 23 December 2026. Merge the work into `main`, tag a version, publish the Zenodo draft and add its DOI (`TASKS.md`, item 13).
- Optional: more published CALPHAD calculations of the same alloys to compare with. The authors have no access to Thermo-Calc, so the paper does not rely on it.
