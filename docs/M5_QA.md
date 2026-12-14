# M5 quality assurance

Baseline: v0.5.0-m4 (5c806b7), 70 tests. This patch adds 59 cases (49 numerical, 10 product), targeting 129 total. No production source or lockfile changes.

## Automated acceptance

Run from repository root with Python 3.12 and the existing locked environment:

```powershell
$env:UV_CACHE_DIR = "$PWD\.uv-cache"
$env:PYTHONPATH = "$PWD\src"
uv run --no-sync ruff check .
uv run --no-sync python -m pytest -q -rs
uv lock --check
```

Require no failures or skips. Run both Windows and Ubuntu CI before merging. Tests use synthetic data, analytical references, tolerances and mathematical invariants; they do not establish empirical business accuracy.

## Manual release gates (record actual results)

- [ ] Clean locked installation on Windows and Linux; record Python and package versions.
- [ ] Desktop browser: all 23 scenarios render and update, overview search and navigation work.
- [ ] Mobile browser: test at 360px and 390px widths, check chart legibility and overflow.
- [ ] Keyboard-only navigation: visible focus, labeled controls, usable sidebar and charts. Record known limitations; do not claim accessibility certification.
- [ ] Vector zero input: expected explanatory warning, recovery on valid input. Repeated eigenvalues: no crash, valid eigenvectors.
- [ ] Record cold startup and first interaction latency, and repeated interaction timings; use actual hardware and report methodology.
- [ ] Review dependency advisories (e.g. GitHub Dependabot or an independently installed audit tool); record date, exact versions and findings. No unresolved critical vulnerabilities before public release.
- [ ] Review source, configuration, Git history and tracked files for credentials, personal data and licensing before changing visibility.
- [ ] Confirm README installation instructions, license, contribution instructions and synthetic-data limitations.

## Evidence and limitations

The patch's numerical tests were executed in the authoring environment alongside the original engine tests. Streamlit AppTest and Ruff were unavailable there; local locked-environment results and hosted CI remain required. UI AppTest is not a real browser or accessibility audit. Coverage is statement coverage only, not proof of correctness. Record browser results and security review separately; do not infer them from passing unit tests.
