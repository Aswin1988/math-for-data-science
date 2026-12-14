from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from math_lab.catalog import MODULES
from math_lab.labs import LABS

APP = Path(__file__).resolve().parents[1] / "src" / "math_lab" / "app.py"
CASES = [(m.name, e) for m in MODULES for e in m.experiments]


def test_registry():
    assert set(LABS) == {e for _, e in CASES}
    assert len(LABS) == 15


@pytest.mark.parametrize(("module", "experiment"), CASES)
def test_lab(module, experiment):
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    app.sidebar.radio(key="module").set_value(module).run()
    app.sidebar.selectbox[0].set_value(experiment).run()
    assert not app.exception
    assert not app.warning
    assert app.subheader[0].value == experiment
    assert len(app.slider) > 0
    assert len(app.get("plotly_chart")) > 0
    assert len(app.code) > 0


def test_reset():
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    initial = app.slider[0].value
    app.slider[0].set_value(4.0).run()
    assert app.slider[0].value == 4.0
    app.sidebar.button[0].click().run()
    assert not app.exception
    assert app.slider[0].value == initial
