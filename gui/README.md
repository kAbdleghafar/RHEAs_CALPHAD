# RHEA9 app

A browser interface to the RHEA9 database. No programming and no licence are needed.

- **One alloy:** type a composition (`HfNbTaTiZr`, `Mo0.5NbTa`, `Ti20V20Cr20Nb40`; at.% or wt.%). The app gives the solidus and liquidus, the range in which the alloy is single bcc,
  the phases against temperature, their compositions at a chosen temperature, a forecast for the cast alloy, and notes on how far the result can be trusted.
- **Alloy list:** the same for up to 25 alloys from a CSV or Excel file.
- **Binary diagram:** any of the 36 binaries.
- **About:** what was tested, how to cite, and the database file.

## Run it on your computer

Python 3.11 or newer.

```
git clone https://github.com/kAbdleghafar/RHEAs_CALPHAD
cd RHEAs_CALPHAD
pip install -r gui/requirements.txt
streamlit run gui/app.py
```

The app opens in the browser at http://localhost:8501. One alloy takes from a few seconds (three elements) to about a minute (five) or several minutes (seven or more). "Quick" accuracy uses a coarser grid:
on seven test alloys it agreed with "Full" within 2 K for solidus, liquidus and solvus.

## Put it online

[Streamlit Community Cloud](https://share.streamlit.io) can host the app from this public repository: sign in with GitHub, choose *Create app*, and give the repository, the branch `main`
and the file `gui/app.py`. A calculation with seven elements needs about 1.3 GB of memory. The free machines are slower than a normal computer, so expect longer waiting times.

## Files

| file | content |
|---|---|
| `app.py` | The interface. |
| `core.py` | The calculations; uses the engine of `../calphad_screen.py` and gives the same numbers. Can be used from Python. |
| `test_core.py` | Tests: `pip install pytest`, then `cd gui && python -m pytest test_core.py`. |
| `../.streamlit/config.toml` | Colours; turns off usage statistics. |
