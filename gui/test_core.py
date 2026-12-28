"""Tests of the calculation core. Run: python -m pytest gui/test_core.py -q   (4 to 5 minutes)"""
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


@pytest.mark.parametrize("bad", ["", "SiNbTi", "20Ti80Nb", "nbti", "Nb", "NbTiNb", "Nb0Ti0", "hello"])
def test_parse_errors(bad):
    with pytest.raises(core.AlloyError):
        core.parse_alloy(bad)


@pytest.mark.parametrize("alloy,T", [("MoNbTaTi", 1273.0), ("CrNbV", 1473.0)])
def test_full_matches_screening(alloy, T, monkeypatch):
    """The app must give the numbers of calphad_screen.py."""
    x = core.parse_alloy(alloy)
    r = core.calculate(x, T)
    monkeypatch.setattr(core.cs, "REPORT_T", [T])
    monkeypatch.setattr(core.cs, "TOL_K", 5.0)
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


AL = os.path.join(core.ROOT, "build", "al")


@pytest.mark.parametrize("ident,T", [("AlNbTiVZr", 1473), ("AlCrMoNbTi", 1673), ("Al0.75CrMoTa0.8Ti", 1573)])
def test_al_matches_stored_results(ident, T):
    """Alloys with Al: the phases and amounts of the stored results of version 11 (build/al/test4), with RHEA10."""
    a = pd.read_csv(os.path.join(AL, "test4", "alloys.csv"))
    a = a[(a.id == ident) & (a["T_K"] == T)].iloc[0]
    x = core.normalise({e: a[e] for e in core.ELEMENTS if e in a.index and a[e] > 0})
    s = pd.read_csv(os.path.join(AL, "test4", "v11_result.csv"))
    s = s[(s.id == ident) & (s["T_K"] == T) & (s.mole_percent >= 1)]
    r = core.calculate(x, T, mode="quick")
    assert r["database"] == "RHEA10-SGTE" and r["cast"] is None and r["T0_K"] is None
    got = r["at_T"][r["at_T"].mole_fraction >= 0.01]
    want = sorted((core.phase_name(p), m / 100) for p, m in zip(s.phase, s.mole_percent))
    have = sorted((p.split(" (")[0].replace("B2", "bcc"), m) for p, m in zip(got.phase, got.mole_fraction))
    assert [p for p, _ in have] == [p for p, _ in want]
    assert [m for _, m in have] == pytest.approx([m for _, m in want], abs=0.005)


def test_b2_and_window():
    """AlNbTi: sigma below the single-phase range, bcc orders to B2 at low temperature."""
    r = core.calculate(core.parse_alloy("AlNbTi2"), 1173.0, mode="quick")
    b2 = r["phases"][r["phases"].phase.str.startswith("B2")]
    assert r["rec"]["T_B2_K"] == pytest.approx(b2.T_K.max(), abs=20)
    assert any("3 of 22" in n for n in r["notes"])


def test_database_choice():
    assert core.database({"Nb": 0.5, "Ti": 0.5}) == core.TDB
    assert core.database({"Al": 0.01, "Ti": 0.99}) == core.TDB_AL


def test_no_false_al_phase():
    """Up to release 1.0.1 RHEA10 gave Al2Ti without Al here."""
    before = core.cs.TOL_K, core.cs.REPORT_T
    r = core.calculate(core.parse_alloy("Al1Nb49.5Ti49.5"), 750.0, mode="quick")
    assert r["false_al"] == [] and set(r["at_T"].phase) == {"bcc", "hcp"}
    assert (core.cs.TOL_K, core.cs.REPORT_T) == before


def test_false_al_phase_is_reported(monkeypatch):
    monkeypatch.setitem(core.cs._W, "al", True)
    monkeypatch.setitem(core.cs._W, "els", ["Al", "Nb", "Ti"])
    phs = [("AL2TI", 0.3, [0.001, 0.379, 0.62], None), ("ALTI3_D019", 0.2, [0.25, 0.05, 0.7], None), ("HCP_A3", 0.5, [0.0, 0.03, 0.97], None)]
    assert core.cs.false_al_phases(phs) == ["AL2TI"]
    note = core.false_al_note([(700.0, "AL2TI"), (800.0, "AL2TI")])
    assert "Al2Ti" in note[0] and "700 and 800 K" in note[0]


@pytest.mark.parametrize("a,b", [("Al", "Al"), ("Nb", "Si")])
def test_binary_errors(a, b):
    with pytest.raises(core.AlloyError):
        core.binary_diagram(a, b)


def test_al_binary():
    d = core.binary_diagram("Al", "Ti")
    assert {"alpha2-Ti3Al", "gamma-TiAl", "hcp", "bcc", "B2", "fcc", "Liquid"} <= set(d.phase)
    g = d[(d.phase == "gamma-TiAl") & (d.T_K == 1300)]
    assert g.x.between(33, 55).all()
