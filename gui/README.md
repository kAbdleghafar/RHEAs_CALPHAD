# RHEA app

A browser interface to the databases RHEA9 (Cr, Hf, Mo, Nb, Ta, Ti, V, W, Zr) and RHEA10 (the same with Al). No programming and no licence are needed.
The app chooses the database by itself: RHEA10 for alloys with Al, RHEA9 for all others.

**Alloys with Al are much less reliable.** The app says so with every result. In heat-treated alloys RHEA10 is right in 79 of 108 states about whether the alloy is a single phase
(always answering "no": 69), and it finds B2 order in only 3 of 22 states that contain it.

- **One alloy:** type a composition (`HfNbTaTiZr`, `Mo0.5NbTa`, `Ti20V20Cr20Nb40`; at.% or wt.%). The app gives the solidus and liquidus, the range in which the alloy is single bcc,
  the phases against temperature, their compositions at a chosen temperature, a forecast for the cast alloy, and notes on how far the result can be trusted.
- **Alloy list:** the same for up to 25 alloys from a CSV or Excel file.
- **Binary diagram:** any of the 45 binaries.
- **About:** what was tested, how to cite, and the database files.

With Al, ordered bcc is shown as "B2" and disordered bcc as "bcc". "Single bcc" means one of them alone, as in the tests of the paper. No forecast for the cast alloy is given,
because its rules were tested only without Al.

## Run it on your computer

Python 3.11 or newer.

```
git clone https://github.com/kAbdleghafar/RHEAs_CALPHAD
cd RHEAs_CALPHAD
pip install -r gui/requirements.txt
streamlit run gui/app.py
```

The app opens in the browser at http://localhost:8501. One alloy takes from a few seconds (three elements) to about a minute (five) or several minutes (seven or more). "Quick" accuracy uses a coarser grid:
on seven test alloys without Al it agreed with "Full" within 2 K for solidus, liquidus and solvus. Alloys with Al take longer, because RHEA10 has about 50 phases: with "Quick" accuracy
about 10 seconds for AlNbTi, 20 for AlNbTiV, one minute for five elements and two minutes for six; "Full" takes up to twice as long.

## Put it online

[Streamlit Community Cloud](https://share.streamlit.io) can host the app from this public repository: sign in with GitHub, choose *Create app*, and give the repository, the branch `main`
and the file `gui/app.py`. A calculation with seven elements, or with Al and five others, needs about 1.4 GB of memory, an Al binary up to 1.4 GB. The free machines are slower than a normal computer, so expect longer waiting times.

## Files

| file | content |
|---|---|
| `app.py` | The interface. |
| `core.py` | The calculations; uses the engine of `../calphad_screen.py` and gives the same numbers. Alloys with Al: same phases as the stored results in all 118 calculated states of heat-treated alloys with four or more elements (the score of the paper counts 108 of them; ten are duplicates or undecided). Can be used from Python. |
| `test_core.py` | Tests: `pip install pytest`, then `cd gui && python -m pytest test_core.py`. |
| `../.streamlit/config.toml` | Colours; turns off usage statistics. |
