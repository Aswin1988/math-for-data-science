"""Presentation contracts for the redesigned scenarios."""

import json
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from math_lab.business import CASES
from math_lab.catalog import MODULES

APP = Path(__file__).resolve().parents[1] / "src" / "math_lab" / "app.py"
MATH_SCENARIOS = [(module.name, experiment) for module in MODULES for experiment in module.experiments]


def open_math(module, experiment):
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    app.sidebar.radio(key="module").set_value(module).run()
    app.sidebar.selectbox[0].set_value(experiment).run()
    assert not app.exception
    return app


def open_business(case):
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Business Lab").run()
    app.sidebar.selectbox(key="business_case").set_value(case).run()
    assert not app.exception
    return app


def assert_presentation(app, explanation_label):
    assert not app.warning
    expanders = {panel.label: panel for panel in app.expander}
    assert set(expanders) == {"Numerical diagnostics", explanation_label}
    diagnostics = expanders["Numerical diagnostics"]
    assert not diagnostics.proto.expanded
    assert len(app.json) == len(diagnostics.get("json")) == 1
    assert app.metric or app.table
    assert app.slider
    assert app.get("plotly_chart")
    for chart in app.get("plotly_chart"):
        layout = json.loads(chart.proto.spec)["layout"]
        assert layout["title"]["text"]
        assert layout["xaxis"]["title"]["text"]
        assert "title" in layout["yaxis"]


@pytest.mark.parametrize(("module", "experiment"), MATH_SCENARIOS)
def test_math_presentation(module, experiment):
    app = open_math(module, experiment)
    assert_presentation(app, "Mathematics and applications")
    assert len(app.latex) == 1
    assert any("Business example" in element.value for element in app.markdown)
    assert any("Assumptions and limitations" in element.value for element in app.markdown)


@pytest.mark.parametrize("case", CASES)
def test_business_presentation(case):
    app = open_business(case)
    assert_presentation(app, "Business implications and model limitations")
    assert any("Synthetic educational simulation" in item.value for item in app.markdown)


def test_vector_chart_encodes_trace_identity_without_color():
    app = open_math("Linear algebra", "Vector operations")
    traces = json.loads(app.get("plotly_chart")[0].proto.spec)["data"]
    assert [trace["line"]["dash"] for trace in traces] == ["solid", "dash", "dot"]
    assert [trace["marker"]["symbol"] for trace in traces] == ["circle", "square", "diamond"]


def test_vector_zero_warning_and_recovery():
    app = open_math("Linear algebra", "Vector operations")
    app.slider(key="lab_A x").set_value(0.0)
    app.slider(key="lab_A y").set_value(0.0).run()
    assert not app.exception
    assert "undefined for a zero vector" in app.warning[0].value
    assert not app.metric
    app.sidebar.button(key="reset_experiment").click().run()
    assert not app.warning
    assert {metric.label: metric.value for metric in app.metric}["Dot product"] == "5"
    assert app.slider[0].key == "lab_1_A x"
    app.slider[0].set_value(-5.0).run()
    app.sidebar.button(key="reset_experiment").click().run()
    assert app.slider[0].key == "lab_2_A x"
    assert app.slider[0].value == 2.0


def test_binomial_impossible_threshold():
    app = open_math("Probability distributions", "Binomial")
    app.slider(key="lab_Trials").set_value(2)
    app.slider(key="lab_Successes (threshold)").set_value(3).run()
    assert {metric.label: metric.value for metric in app.metric} == {
        "Exactly at threshold": "0.00%",
        "At or below threshold": "100.00%",
    }
    assert any("3 successes are impossible in 2 trials" in item.value for item in app.markdown)


def test_churn_metrics_and_interpretation_follow_inputs():
    app = open_business("Customer churn probability")
    assert {metric.label: metric.value for metric in app.metric}["Churn given alert"] == "30.8%"
    next(slider for slider in app.slider if slider.label == "Alert sensitivity").set_value(0.2).run()
    assert {metric.label: metric.value for metric in app.metric}["Churn given alert"] == "10.0%"
    assert any("+0.0 percentage points" in item.value for item in app.markdown)


def test_budget_allocation_metrics_match_reference():
    app = open_business("Marketing budget allocation")
    assert {metric.label: metric.value for metric in app.metric} == {
        "Channel A allocation": "75.00",
        "Channel B allocation": "25.00",
    }


def test_navigation_restores_previous_selections():
    app = open_math("Regression", "Logistic regression")
    app.sidebar.radio(key="section").set_value("Business Lab").run()
    app.sidebar.selectbox(key="business_case").set_value("A/B testing decisions").run()
    app.sidebar.radio(key="section").set_value("Home").run()
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    assert app.sidebar.radio(key="module").value == "Regression"
    assert app.sidebar.selectbox[0].value == "Logistic regression"
    app.sidebar.radio(key="section").set_value("Business Lab").run()
    assert app.sidebar.selectbox(key="business_case").value == "A/B testing decisions"
    assert not app.exception
