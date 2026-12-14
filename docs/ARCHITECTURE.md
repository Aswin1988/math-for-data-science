# Architecture

Run `streamlit_app.py` from the repository root. The entry point loads the application from `src/math_lab` without requiring a custom `PYTHONPATH`. The implementation remains in `src/math_lab/app.py`.

| Component | Responsibility |
| --- | --- |
| `app.py`, `catalog.py`, `experience.py` | Section navigation, experiment metadata, catalog search, and learning paths |
| `labs.py`, `business.py`, `presentation.py` | Controls, synthetic examples, reusable results and diagnostics, and Plotly charts |
| `core/` | Numerical computation independent of Streamlit |
| `tests/` | Reference and boundary cases, catalog coverage, and Streamlit AppTest scenarios |
| `pyproject.toml`, `uv.lock` | Python and dependency declarations and the reproducible environment |

The app runs in one Python process and needs no database, API key, or external compute service. Source-based installation is the supported distribution workflow. See the [engine reference](M1_ENGINE.md), [browser evidence](M6B3_VALIDATION.md), and [release plan](M6_RELEASE.md).
