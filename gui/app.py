"""
RHEA9 app: phase equilibria of refractory high-entropy alloys in the browser.

    pip install -r gui/requirements.txt
    streamlit run gui/app.py
"""
import io
import multiprocessing as mp
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import pandas as pd  # noqa: E402
import plotly.graph_objects as go  # noqa: E402
import streamlit as st  # noqa: E402

import core  # noqa: E402

REPO = "https://github.com/kAbdleghafar/RHEAs_CALPHAD"
# one colour per phase family (fixed, also when a phase is absent); a second phase of the same family is dashed
COLOUR = {"Liquid": "#f47230", "bcc": "#257de0", "hcp": "#00b894", "fcc": "#008a17", "omega": "#ec4647",
          "Laves C14": "#ee7fac", "Laves C15": "#6a4ce2", "Laves C36": "#f2a600"}
MAX_LIST = 25
MODE = {"Quick": "quick", "Full (as in the paper)": "full"}

st.set_page_config(page_title="RHEA9: refractory alloy phases", page_icon=":material/experiment:", layout="wide")


@st.cache_resource
def pool():
    """Calculations run in their own processes: the engine keeps its state in module variables."""
    return ProcessPoolExecutor(max_workers=max(1, min(2, (os.cpu_count() or 2) - 1)), mp_context=mp.get_context("spawn"))


@st.cache_data(show_spinner=False, max_entries=200)
def run(items, T_K, mode):
    return pool().submit(core.calculate, dict(items), T_K, mode).result()


@st.cache_data(show_spinner=False, max_entries=36)
def binary(a, b):
    return pool().submit(core.binary_diagram, a, b).result()


def deg(T_K, unit, offset=273.15):
    return T_K if unit == "K" else T_K - offset


def show_T(T_K, unit):
    return f"{deg(T_K, unit):.0f} {unit}"


def phase_chart(r, unit):
    d, fig = r["phases"], go.Figure()
    temps = sorted(d.T_K.unique())
    for ph in sorted(d.phase.unique(), key=lambda p: (list(COLOUR).index(p.split(" (")[0]) if p.split(" (")[0] in COLOUR else 99, p)):
        q = d[d.phase == ph].set_index("T_K").mole_fraction.reindex(temps)
        base = ph.split(" (")[0]
        fig.add_scatter(x=[deg(t, unit) for t in temps], y=q.fillna(0).where(q.notna() | q.shift().notna() | q.shift(-1).notna()), name=ph, mode="lines",
                        line=dict(color=COLOUR.get(base, "#888"), width=2.5, dash="solid" if base == ph else "dash"),
                        hovertemplate="%{y:.1%}")
    if r["T_K"]:
        fig.add_vline(x=deg(r["T_K"], unit), line=dict(color="#888", width=1, dash="dot"), annotation_text="chosen temperature", annotation_position="bottom right", annotation_font_size=11)
    fig.update_layout(height=400, margin=dict(l=10, r=10, t=30, b=10), hovermode="x unified", legend=dict(orientation="h", y=1.12),
                      xaxis_title=f"Temperature ({unit})", yaxis_title="Mole fraction of phase", yaxis=dict(range=[-0.02, 1.04], tickformat=".0%"),
                      xaxis=dict(hoverformat=".0f"))
    return fig


def alloy_tab(unit):
    with st.form("alloy"):
        c = st.columns([3, 1.2, 1.4, 1.8], vertical_alignment="bottom")
        text = c[0].text_input("Alloy", "HfNbTaTiZr", help="Element symbols with amounts. An element without a number counts as 1. "
                               "Examples: HfNbTaTiZr, Mo0.5NbTa, Ti20V20Cr20Nb40.")
        basis = c[1].selectbox("Amounts in", ["at.%", "wt.%"])
        T = c[2].number_input(f"Temperature of interest ({unit})", value=1200 if unit == "°C" else 1473, step=25)
        mode = c[3].selectbox("Accuracy", list(MODE), help="Quick uses a coarser temperature grid and fewer repeats. On seven test alloys it agreed with full accuracy within 2 K "
                              "and took about half the time, but it can miss a narrow two-phase range.")
        go_ = st.form_submit_button("Calculate", type="primary")
    if go_:
        st.session_state.pop("result", None)
        try:
            x = core.parse_alloy(text, "wt" if basis == "wt.%" else "at")
            T_K = float(T) + (273.15 if unit == "°C" else 0)
            if not 700 <= T_K <= 3400:
                raise core.AlloyError("Choose a temperature between 700 and 3400 K (427 and 3127 °C).")
            with st.spinner(f"Calculating {core.label(x)} at.%. This takes from some seconds to a few minutes; more elements take longer."):
                st.session_state.result = run(tuple(x.items()), T_K, MODE[mode])
        except core.AlloyError as e:
            st.error(str(e))
        except Exception as e:  # a failed calculation must not take the page down
            pool.clear()
            st.error(f"The calculation failed ({type(e).__name__}). Try the other accuracy setting, or report the alloy at {REPO}/issues.")
    r = st.session_state.get("result")
    if r is None:
        st.info("Enter an alloy and press Calculate.")
        return
    q = r["rec"]
    st.subheader(core.label(r["x"]) + " at.%")
    m = st.columns(4)
    m[0].metric("Begins to melt (solidus)", show_T(q["T_solidus_K"], unit))
    m[1].metric("Fully molten (liquidus)", show_T(q["T_liquidus_K"], unit))
    if q["bcc_window_K"] <= 0:
        m[2].metric("Single bcc down to", "no single-bcc range")
    else:
        none = q["first_second_phase"].startswith("none above")
        m[2].metric("Single bcc down to", ("below " if none else "") + show_T(q["T_solvus_K"], unit))
    m[3].metric("Next phase on cooling", "none" if q["first_second_phase"].startswith("none") else q["first_second_phase"])

    st.plotly_chart(phase_chart(r, unit), width="stretch")
    if (r["phases"].phase == "bcc (2)").any():
        st.caption("Two bcc phases are numbered by amount: “bcc (2)” is the smaller one at each temperature.")

    a, b = st.columns(2)
    with a:
        st.markdown(f"**Phases at {show_T(r['T_K'], unit)}** (compositions in at.%)")
        st.dataframe(r["at_T"].drop(columns="T_K").rename(columns={"phase": "Phase", "mole_fraction": "Mole fraction"}), hide_index=True, width="stretch")
        st.markdown("**After casting**")
        single, why = r["cast"]
        st.markdown(("Probably single bcc" if single else "Probably more than one phase") + f": {why} "
                    "These two rules were right for 57 of 62 cast alloys, and for 13 of 22 newer ones.")
    with b:
        st.markdown("**How reliable is this?**")
        st.markdown("\n".join(f"- {n}" for n in r["notes"]))
    if r["mode"] == "quick":
        st.caption("Quick calculation. Repeat it with full accuracy before you publish the numbers.")
    name = core.label(r["x"]).replace(" ", "")
    st.download_button("Download phase table (CSV)", r["phases"].to_csv(index=False), f"RHEA9_{name}.csv", "text/csv")


def binary_tab(unit):
    c = st.columns([1, 1, 3], vertical_alignment="bottom")
    a = c[0].selectbox("First element", core.ELEMENTS, index=core.ELEMENTS.index("Ti"))
    b = c[1].selectbox("Second element", [e for e in core.ELEMENTS if e != a], index=2)
    if c[2].button("Draw phase diagram", type="primary"):
        try:
            with st.spinner(f"Calculating {a}–{b}. This takes about ten seconds."):
                st.session_state.binary = (a, b, binary(*sorted((a, b))))
        except Exception as e:
            pool.clear()
            st.error(f"The diagram could not be calculated ({type(e).__name__}).")
    if "binary" not in st.session_state:
        return
    a, b, d = st.session_state.binary
    d = d.assign(at=d.x if b == sorted((a, b))[1] else 100 - d.x)
    fig = go.Figure()
    p, q = d.iloc[0::2], d.iloc[1::2]          # the two ends of each two-phase field
    fig.add_scatter(x=[v for m, n in zip(p["at"], q["at"]) for v in (m, n, None)], y=[v for t in deg(p.T_K, unit) for v in (t, t, None)],
                    mode="lines", name="two phases", line=dict(color="rgba(128,128,128,0.35)", width=1), hoverinfo="skip")
    for ph, g in d.groupby("phase"):
        fig.add_scatter(x=g["at"], y=deg(g.T_K, unit), mode="markers", name=ph, marker=dict(size=5, color=COLOUR.get(ph, "#888")),
                        hovertemplate=f"%{{x:.1f}} at.% {b}, %{{y:.0f}} {unit}")
    fig.update_layout(height=520, margin=dict(l=10, r=10, t=30, b=10), xaxis=dict(title=f"at.% {b}", range=[0, 100]), yaxis_title=f"Temperature ({unit})",
                      legend=dict(orientation="h", y=1.08), title=None)
    st.markdown(f"**{a}–{b}**: coloured points are phase boundaries, grey areas hold two phases.")
    st.plotly_chart(fig, width="stretch")
    st.download_button("Download boundaries (CSV)", d[["T_K", "phase", "at"]].rename(columns={"at": f"at.% {b}"}).to_csv(index=False), f"RHEA9_{a}-{b}.csv", "text/csv")


def list_tab(unit):
    st.markdown(f"Upload a CSV or Excel file with one alloy per row and one column per element (at.% or mole fraction). Up to {MAX_LIST} alloys here. "
                f"For longer lists use `calphad_screen.py` from the [repository]({REPO}).")
    st.download_button("Download an example", "Alloy," + ",".join(core.ELEMENTS) + "\nHfNbTaTiZr,0,20,0,20,20,20,0,0,20\nMoNbTaW,0,0,25,25,25,0,0,25,0\n", "example.csv")
    c = st.columns([3, 1.4, 1.8], vertical_alignment="bottom")
    f = c[0].file_uploader("Alloy list", type=["csv", "xlsx"])
    T = c[1].number_input(f"Temperature ({unit})", value=1200 if unit == "°C" else 1473, step=25, key="list_T")
    mode = c[2].selectbox("Accuracy", list(MODE), key="list_mode")
    if f is not None and c[0].button("Calculate list", type="primary"):
        st.session_state.pop("list", None)
        T_K = float(T) + (273.15 if unit == "°C" else 0)
        try:
            d = pd.read_excel(f) if f.name.lower().endswith("xlsx") else pd.read_csv(f)
        except Exception:
            st.error("The file could not be read. Save it as CSV or XLSX with one column per element.")
            return
        d.columns = d.columns.astype(str).str.strip()
        els = [c_ for c_ in d.columns if c_ in core.cs.ALL_ELEMENTS]
        if not els:
            st.error("No element columns found. The first row must contain element symbols such as Nb, Ti, Zr.")
            return
        if not 700 <= T_K <= 3400:
            st.error("Choose a temperature between 700 and 3400 K (427 and 3127 °C).")
            return
        if len(d) > MAX_LIST:
            st.warning(f"The file has {len(d)} rows; only the first {MAX_LIST} are calculated.")
            d = d.head(MAX_LIST)
        rows, bar = [], st.progress(0.0, "Calculating")
        for k, (_, w) in enumerate(d.iterrows()):
            name = str(w["Alloy"]) if "Alloy" in d else f"row {k + 1}"
            try:
                x = core.normalise({e: float(w[e]) for e in els if pd.notna(w[e])})
                bar.progress(k / len(d), f"{k + 1} of {len(d)}: {core.label(x)}")
                r = run(tuple(x.items()), T_K, MODE[mode])
                q = r["rec"]
                rows.append({"Alloy": name, "at.%": core.label(x), f"Solidus ({unit})": round(deg(q["T_solidus_K"], unit)), f"Liquidus ({unit})": round(deg(q["T_liquidus_K"], unit)),
                             f"Single bcc down to ({unit})": round(deg(q["T_solvus_K"], unit)) if q["bcc_window_K"] > 0 else None,
                             "Next phase on cooling": q["first_second_phase"],
                             f"Phases at {show_T(T_K, unit)}": " + ".join(f"{p} {100 * v:.0f}%" for p, v in zip(r["at_T"].phase, r["at_T"].mole_fraction)),
                             "Cast": "single bcc" if r["cast"][0] else "more phases", "Problem": ""})
            except (core.AlloyError, ValueError) as e:
                rows.append({"Alloy": name, "Problem": str(e)})
            except Exception as e:
                pool.clear()
                rows.append({"Alloy": name, "Problem": f"calculation failed ({type(e).__name__})"})
        bar.empty()
        st.session_state.list = pd.DataFrame(rows)
    if "list" in st.session_state:
        st.dataframe(st.session_state.list, hide_index=True, width="stretch")
        st.download_button("Download results (CSV)", st.session_state.list.to_csv(index=False), "RHEA9_list.csv", "text/csv")


def about_tab():
    st.markdown(f"""
RHEA9-SGTE is an open CALPHAD database for alloys of {', '.join(core.ELEMENTS[:-1])} and {core.ELEMENTS[-1]}. It covers the liquid, bcc, hcp, fcc, omega and the
Laves phases C14, C15 and C36. It is built from published binary assessments, mainly the SGTE collection (Hallstedt, Calphad 89 (2025) 102833),
and has parameters of its own for four ternary systems.

**What was tested**
""")
    st.dataframe(pd.DataFrame(core.RELIABILITY, columns=["Question", "Reliability", "Evidence"]), hide_index=True, width="stretch")
    st.markdown(f"""
**Not included:** Al, Si, oxygen, nitrogen, carbon, ordered bcc (B2) and all other elements.

**Please cite** this database, Hallstedt (2025) and the assessments of the systems you use. They are listed at the top of the database file.
Database: CC BY 4.0. Code: MIT. Source, tests and documentation: [{REPO.split('//')[1]}]({REPO})
""")
    with open(core.TDB, "rb") as f:
        st.download_button("Download the database (TDB)", io.BytesIO(f.read()), "RHEA9-SGTE.tdb", "text/plain")


def main():
    a, b = st.columns([5, 1], vertical_alignment="bottom")
    a.header("RHEA9: phases of refractory high-entropy alloys")
    a.caption("Open CALPHAD database for Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr. Calculated equilibria, not measurements.")
    unit = b.radio("Temperatures in", ["°C", "K"], horizontal=True)
    tabs = st.tabs(["One alloy", "Alloy list", "Binary diagram", "About"])
    with tabs[0]:
        alloy_tab(unit)
    with tabs[1]:
        list_tab(unit)
    with tabs[2]:
        binary_tab(unit)
    with tabs[3]:
        about_tab()


if __name__ == "__main__":
    main()
