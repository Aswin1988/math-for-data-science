from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest

from math_lab.business import CASES, allocation_result

APP = Path(__file__).resolve().parents[1] / "src" / "math_lab" / "app.py"


@pytest.mark.parametrize("case", CASES)
def test_business_case(case):
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Business Lab").run()
    app.sidebar.selectbox[0].set_value(case).run()
    assert not app.exception
    assert len(app.metric) >= 1
    assert len(app.get("plotly_chart")) >= 1


@pytest.mark.parametrize(("a", "b", "expected"), [(2, 1, 75), (1, 1, 50), (4, 0.1, 100)])
def test_allocation(a, b, expected):
    x, y = allocation_result(100, a, b)
    assert x == pytest.approx(expected, abs=1e-5)
    assert x + y == pytest.approx(100)
    assert min(x, y) >= 0
