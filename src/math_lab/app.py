"""Home and section navigation for the interactive laboratory."""

import streamlit as st

from math_lab.business import CASES, render_business
from math_lab.catalog import MODULES
from math_lab.experience import overview
from math_lab.labs import render
from math_lab.presentation import remember_selection

TITLE = "Data Science Mathematics Lab"
SECTIONS = ("Home", "Mathematics Lab", "Business Lab", "Learning Paths")


def home():
    st.title(TITLE)
    st.write(
        "Explore the mathematics behind data science. Change a parameter, see how the "
        "result moves, and connect what you observe to a practical problem."
    )
    st.header("Choose where to start")

    math, business, learning = st.columns(3)
    with math:
        st.subheader("Mathematics Lab")
        st.write(f"Work through {sum(len(module.experiments) for module in MODULES)} experiments "
                 f"in {len(MODULES)} modules, from vectors to hypothesis tests.")
        st.button("Open Mathematics Lab", on_click=open_section, args=("Mathematics Lab",))
    with business:
        st.subheader("Business Lab")
        st.write(f"Explore {len(CASES)} synthetic cases in areas such as churn, marketing "
                 "budgets, and A/B testing.")
        st.button("Open Business Lab", on_click=open_section, args=("Business Lab",))
    with learning:
        st.subheader("Learning Paths")
        st.write("Follow a guided sequence, search the scenario catalog, or look up a term.")
        st.button("Open Learning Paths", on_click=open_section, args=("Learning Paths",))

    st.write("The labs use educational models and synthetic examples.")


def open_section(section):
    st.session_state["section"] = section


def mathematics():
    selection = remember_selection(st.sidebar, "radio", "Module", [module.name for module in MODULES], "module")
    module = next(module for module in MODULES if module.name == selection)
    st.title("Mathematics Lab")
    st.header(module.name)
    experiment = remember_selection(
        st.sidebar, "selectbox", "Experiment", module.experiments, f"experiment_{selection}"
    )
    reset = st.sidebar.button("Reset experiment", key="reset_experiment")
    if st.session_state.get("active_lab") != experiment or reset:
        for key in list(st.session_state):
            if key.startswith("lab_"):
                del st.session_state[key]
        st.session_state["active_lab"] = experiment
    if reset:
        st.session_state["experiment_revision"] = st.session_state.get("experiment_revision", 0) + 1
    render(experiment, revision=st.session_state.get("experiment_revision", 0))


st.set_page_config(page_title=TITLE, layout="wide")
st.sidebar.title("Mathematics Lab")
section = st.sidebar.radio("Section", SECTIONS, key="section")
{"Home": home, "Mathematics Lab": mathematics, "Business Lab": render_business,
 "Learning Paths": overview}[section]()
