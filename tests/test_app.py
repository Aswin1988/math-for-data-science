from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "src" / "math_lab" / "app.py"


def test_navigation():
    app = AppTest.from_file(APP, default_timeout=15).run()
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    assert not app.exception
    assert len(app.sidebar.radio(key="module").options) == 8
    for name in app.sidebar.radio(key="module").options:
        app.sidebar.radio(key="module").set_value(name).run()
        assert not app.exception
        assert app.header[0].value == name


@pytest.mark.parametrize("section", ["Mathematics Lab", "Business Lab", "Learning Paths"])
def test_home_destination(section):
    app = AppTest.from_file(APP, default_timeout=15).run()
    assert not app.exception
    assert app.title[0].value == "Data Science Mathematics Lab"
    navigation = app.sidebar.radio(key="section")
    assert navigation.value == "Home"
    assert navigation.options == ["Home", "Mathematics Lab", "Business Lab", "Learning Paths"]
    assert not app.sidebar.checkbox

    next(button for button in app.button if button.label == f"Open {section}").click().run()
    assert not app.exception
    assert app.sidebar.radio(key="section").value == section
    assert app.title[0].value == section

    app.sidebar.radio(key="section").set_value("Home").run()
    assert not app.exception
    assert app.title[0].value == "Data Science Mathematics Lab"
    assert not app.slider
