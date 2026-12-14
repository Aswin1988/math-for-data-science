"""Learning catalog and overview for the interactive lab."""

import streamlit as st

from math_lab.business import CASES
from math_lab.catalog import MODULES


def entries():
    return [(m.name, e) for m in MODULES for e in m.experiments] + [
        ("Business applications", case) for case in CASES
    ]


def search_catalog(query):
    terms = query.casefold().split()
    return [(group, name) for group, name in entries()
            if all(term in f"{group} {name}".casefold() for term in terms)]


def overview():
    st.title("Learning Paths")
    st.write("Understand the mathematics behind data science, then apply it to business problems.")
    a, b, c = st.columns(3)
    a.metric("Modules", len(MODULES))
    b.metric("Math experiments", sum(len(m.experiments) for m in MODULES))
    c.metric("Business cases", len(CASES))
    st.subheader("Suggested learning paths")
    st.markdown("**Foundations:** Linear algebra → Probability → Descriptive statistics")
    st.markdown("**Modeling:** Distributions → Calculus → Optimization → Regression")
    st.markdown("**Decision-making:** Hypothesis testing → Business applications")
    st.subheader("Experiment catalog")
    query = st.text_input("Search experiments", placeholder="Try regression or churn")
    results = search_catalog(query)
    st.write(f"{len(results)} matching scenarios. Use the sidebar to open an experiment.")
    if results:
        st.table([{"Module": group, "Experiment": name} for group, name in results])
    else:
        st.info("No matches. Try a shorter search term.")
    with st.expander("Mathematical glossary"):
        st.markdown("""
- **Eigenvector:** A nonzero vector whose direction is preserved up to scalar multiplication.
- **Conditional probability:** Probability of an event given another event.
- **Correlation:** Strength and direction of a linear association, not causation.
- **Distribution:** A description of possible outcomes and their probabilities or density.
- **Gradient:** Vector of partial derivatives of a scalar function.
- **Regression:** A model relating outcomes to input features.
- **Confidence interval:** An interval from a procedure with stated long-run coverage.
- **P-value:** Probability, under the null model, of a statistic at least as extreme as observed.
""")
    st.write("Business examples use synthetic data and are intended for learning, not decisions.")
