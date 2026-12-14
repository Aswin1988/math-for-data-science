from pathlib import Path

from streamlit.testing.v1 import AppTest

from math_lab.experience import entries, search_catalog

APP = Path(__file__).resolve().parents[1] / "src" / "math_lab" / "app.py"


def test_catalog_count():
    assert len(entries()) == 23
    assert len(set(entries())) == 23


def test_catalog_search():
    assert len(search_catalog("  REGRESSION ")) == 2
    assert len(search_catalog("customer churn")) == 1
    assert search_catalog("no such experiment") == []
    assert search_catalog("") == entries()


def test_overview_navigation():
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.sidebar.radio(key="section").set_value("Learning Paths").run()
    assert not app.exception
    assert app.title[0].value == "Learning Paths"
    assert len(app.metric) == 3
    app.text_input[0].set_value("churn").run()
    assert not app.exception
    assert len(app.table) == 1
    app.text_input[0].set_value("no such experiment").run()
    assert not app.exception
    assert len(app.info) == 1
    app.sidebar.radio(key="section").set_value("Mathematics Lab").run()
    assert not app.exception
    assert len(app.sidebar.radio(key="module").options) == 8
