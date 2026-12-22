# Paper draft

**Status:** first draft for a journal such as *Calphad*. Methods and validation are written; abstract, introduction, discussion and conclusions are plans.

| File | Content |
|---|---|
| `manuscript.md` | The text (Markdown, citations as `[@key]`). Open points are marked **[check]**. |
| `references.bib` | References. The journal articles were matched to their Crossref records. |
| `make_figures.py`, `figures/` | The three figures, drawn from the result files. |
| `check_numbers.py`, `numbers.txt` | Recomputes the main scores from the result files. |

```
python make_figures.py
python check_numbers.py > numbers.txt
pandoc manuscript.md --citeproc -o manuscript.docx      # Word version; not stored here
```

**To do**

- Authors, affiliations, contributions, funding, competing interests, and the declaration on generative AI.
- Turn the sources of Table 1 into numbered references (the full list is in the main `README.md`).
- Repeat the sensitivity test of the estimated Laves endmembers with the final database.
- Title of Nikitin and Mikheyev (1971), and the COST 507 report details of Saunders (1998).
- Tag a version and add a DOI for the data.
- A comparison with a commercial database on the same alloys, if one is available.
