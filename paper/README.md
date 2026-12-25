# Paper draft

**Status:** first draft for a journal such as *Calphad*. All sections are written; the declarations and the points below are open.

| File | Content |
|---|---|
| `manuscript.md` | The text (Markdown, citations as `[@key]`; pandoc turns them into numbers [1], [2], … in order of appearance). Open points are marked **[check]**. |
| `references.bib` | References. The journal articles were matched to their Crossref records, except Huang and Selleby (1997), Nikitin and Mikheev (1971), the COST 507 report and Mikheev and Belousov (1961; cited after DMIC Report 183, original not seen), which have none that we found. |
| `elsevier-with-titles.csl` | Numbered citation style used by *Calphad*, from the Citation Style Language project (CC BY-SA 3.0), with small changes listed in the file. |
| `cover_letter.md` | Draft of the letter to the editor. Points for the authors are marked **[check]**. |
| `make_figures.py`, `figures/` | The seven figures, drawn from the result files. |
| `check_numbers.py`, `numbers.txt` | Recomputes the main scores from the result files. |

```
python make_figures.py
python check_numbers.py > numbers.txt
pandoc manuscript.md --citeproc -o manuscript.docx      # Word version; not stored here
```

**Al part (25 December 2026):** sections 2.7, 3.9 and 4.5, tables 11 and 12, figure 7, and changes in the abstract, introduction, limitations and conclusions. The numbers are at the end of `numbers.txt`.

**Review of the Al part (25 December 2026).** Added after a critical reading: significance tests and resampling of the class score, a run of all 108 states without the ternary terms, a baseline for whole phase sets, the share of estimated parameters, the result for cast alloys, two alloys without an ordering transition, and a comparison with the ordering temperatures of Müller et al.

**Search for open databases (25 December 2026).** Web, arXiv, OpenAlex, Zenodo and GitHub. No open database was found that describes Al with all nine metals.

| Source | Why it is not equivalent |
|---|---|
| MatCalc mc_fe 2.062, mc_ni 2.036, mc_al 2.037 (Open Database License) | no Zr; no Ta; no Hf, Mo, Nb, Ta, V, W |
| COST 507 (file at opencalphad.com) | all ten elements, but bcc interactions for 17 of 45 pairs and no Al–Hf |
| RAPTOR (commit 17b5795, unchanged) | nine metals, no Al, no liquid |
| ORCHID (arXiv:2610.41164) | literature data and binary diagrams, no multicomponent database |
| Müller et al. (2020), Ta–Nb–Mo–Cr–Ti–Al | built on the commercial database FRAN |

Second search on the same day, with the same result: still no open database for all nine metals, or for these with Al. New work that is now cited: GibbScope (arXiv:2611.12616; browser tool for the SGTE binaries), Cr–Ta–V–W (Sun et al. 2025; bcc only, from first principles), and assessments of Cr–Hf–Nb (de Oliveira et al. 2026) and Al–Cr–Zr (Ye et al. 2026). The last two are not in the databases, which were frozen before.

The programme of the CALPHAD 2026 conference could not be opened (server error, tried twice). According to a search engine, it lists databases for Mo–Nb–Ta–V–W and Nb–Ti; whether they are open is not known.

**To do**

- Authors, affiliations, contributions, funding and competing interests.
- Section 2.8 and the declaration on generative AI: the authors must check that they are true, and add the model versions and what they checked themselves.
- The note at the top of the manuscript has to be removed before submission.
- Optional: more published CALPHAD calculations of the same alloys to compare with. The authors have no access to Thermo-Calc, so the paper does not rely on it.

**References (25 December 2026).** The corrections that the author made in the Word file are in `references.bib`. The page numbers of the COST 507 report were confirmed in its scan (opencalphad.com), and the title of Huang and Selleby (1997) on the publisher's page. The title and pages of Nikitin and Mikheev (1971) are those given by the author; we found no online record. For ORCHID we kept the title of the current arXiv version (v2). Words with -ise/-ize are now written with -ize throughout, as the author did in one place.

**Change of 25 December 2026.** All results of RHEA10 version 11 were calculated again with a better search for the equilibrium (`../build/al/README.md`, "Better search"). Table 11 and Fig. 7a changed (151 instead of 153 of 248);
the scores of the alloys with four or more elements and of RHEA9 did not.
