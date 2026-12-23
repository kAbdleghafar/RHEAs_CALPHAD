"""Tests of the calculation core. Run: python -m pytest gui/test_core.py -q   (about 2 minutes)"""
import os

import pandas as pd
import pytest

import core


def test_parse():
    x = core.parse_alloy("HfNbTaTiZr")
    assert len(x) == 5 and abs(sum(x.values()) - 1) < 1e-12 and abs(x["Hf"] - 0.2) < 1e-12
    assert core.parse_alloy("Ti20 Nb60, Zr 20") == pytest.approx({"Nb": 0.6, "Ti": 0.2, "Zr": 0.2})
    assert core.parse_alloy("Mo0.5NbTa")["Mo"] == pytest.approx(0.2)
    assert core.parse_alloy("Nb50Ti50", "wt")["Ti"] == pytest.approx((50 / 47.867) / (50 / 47.867 + 50 / 92.90637))


@pytest.mark.parametrize("bad", ["", "AlNbTi", "20Ti80Nb", "nbti", "Nb", "NbTiNb", "Nb0Ti0", "hello"])
def test_parse_errors(bad):
    with pytest.raises(core.AlloyError):
        core.parse_alloy(bad)


@pytest.mark.parametrize("alloy,T", [("MoNbTaTi", 1273.0), ("CrNbV", 1473.0)])
def test_full_matches_screening(alloy, T):
    """The app must give the numbers of calphad_screen.py."""
    x = core.parse_alloy(alloy)
    r = core.calculate(x, T)
    core.cs.REPORT_T = [T]
    s = core.cs.screen_alloy((0, x))
    for k in ("T_liquidus_K", "T_solidus_K", "T_solvus_K", "bcc_window_K"):
        assert r["rec"][k] == pytest.approx(s[k], abs=5.1), k
    assert r["at_T"].mole_fraction.sum() == pytest.approx(1, abs=0.01)
    f = r["phases"].groupby("T_K").mole_fraction.sum()
    assert f.min() > 0.98 and f.max() < 1.02
    assert r["phases"].loc[r["phases"].T_K == r["phases"].T_K.max(), "phase"].tolist() == ["Liquid"]


def test_t0_matches_ml():
    d = pd.read_csv(os.path.join(core.ROOT, "ml", "data", "t0.csv")).set_index("key")
    k = next(k for k in d.index if d.T0_bcc_hcp_K[k] > 600)
    r = core.calculate(core.parse_alloy(k), None, mode="quick")
    assert r["T0_K"] == pytest.approx(d.T0_bcc_hcp_K[k], abs=1)
    assert r["cast"][0] is False


def test_binaries():
    """Cr-Nb: Laves near 33 at.% Nb, eutectics; Nb-Ta: no second solid; order of the elements does not matter."""
    d = core.binary_diagram("Cr", "Nb")
    lav = d[(d.phase == "Laves C15") & (d.T_K == 1500)]
    assert len(lav) and lav.x.between(30, 38).all()
    assert (d[(d.T_K == 1500)].phase.isin(["bcc", "Laves C15"])).all()
    r = core.binary_diagram("Nb", "Cr")
    assert r.x.sort_values().values == pytest.approx((100 - d.x).sort_values().values, abs=0.02)
    assert set(core.binary_diagram("Nb", "Ta").phase) == {"bcc", "Liquid"}
