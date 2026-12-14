# Contributing

Read the [README](README.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Report reproducible bugs or documentation errors. Contributions are welcome under the [MIT License](LICENSE).

## Report a problem

Use the [bug report form](https://github.com/Aswin1988/math-for-data-science/issues/new/choose) for application or documentation defects. Include the scenario, commit or release, operating system, browser, viewport if relevant, input values, expected result, and steps to reproduce it. Redact personal data and credentials from logs and screenshots. Use the [security policy](SECURITY.md) for vulnerability reports.

## Develop locally

1. Create a focused branch from `main`.
2. Install Python 3.12 and run `uv sync --locked --python 3.12 --no-python-downloads`.
3. Follow the [README](README.md#quick-start) to exercise the affected workflow locally.
4. Keep computation independent of Streamlit. Use deterministic seeds, document numerical assumptions, and compare changes against known reference cases.
5. Run the checks below and describe the actual results in the pull request.

```bash
uv run --no-sync python -m pytest -q -rs
uv run --no-sync ruff check .
uv lock --check --offline
git diff --check
```

Include a focused regression test when fixing a defect. For presentation changes, describe the browser and viewport and include sanitized screenshots where they clarify the behavior. Keep dependency updates scoped and explain why each change is needed.
