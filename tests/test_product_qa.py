"""UI boundary checks; requires the project's locked Streamlit environment."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from math_lab.business import allocation_result

APP = Path(__file__).resolve().parents[1] / 'src' / 'math_lab' / 'app.py'


@pytest.mark.parametrize('budget,a,b', [(10, .1, 4), (1000, 4, .1), (10, .1, .1),
                                         (1000, 2, 3), (100, 4, 4)])
def test_allocation_boundaries(budget, a, b):
    x, y = allocation_result(budget, a, b)
    expected = budget*max(0, min(1, (2+a-b)/4))
    assert x == pytest.approx(expected, abs=1e-4)
    assert x+y == pytest.approx(budget)
    assert min(x, y) >= 0


@pytest.mark.parametrize('module,experiment,values', [
    ('Linear algebra', 'Eigenvectors', [0., 0., 0.]),
    ('Linear algebra', 'Eigenvectors', [-3., 2., 3.]),
    ('Descriptive statistics', 'Correlation', [-1., 10]),
    ('Probability distributions', 'Binomial', [1, 0., 100]),
    ('Probability distributions', 'Poisson', [0., 0]),
])
def test_math_slider_boundaries(module, experiment, values):
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    app.sidebar.radio(key="module").set_value(module).run()
    app.sidebar.selectbox[0].set_value(experiment).run()
    for i, value in enumerate(values):
        app.slider[i].set_value(value)
    app.run()
    assert not app.exception
    assert not app.warning
    assert app.get('plotly_chart')
