# Browser and performance validation

Run date **2026-12-14**. The application evaluated was the v1.0.0 release candidate.

The checks cover sampled Chromium workflows and do not establish WCAG conformance, cross-browser coverage, or physical-device coverage.

## Environment and scope

- Windows 11, NT build 26300, AMD Ryzen 5 5600H, 7.3 GiB visible RAM. Python 3.12.12, uv 0.10.2, Streamlit 1.68.0, Plotly 6.9.0, pandas 3.1.2.
- Installed Chrome 158.0.8127.90 in a disposable headless profile, driven by the Chrome DevTools Protocol from Node 22.23.2. Test servers and the browser debugging endpoint were bound to loopback. Browser profiles and screenshots contained synthetic application data.
- Browser tests used native keyboard events and pointer actions for range controls. Tab and Enter were driven through Chrome. The responsive touch sample used emulated touch events. The checked routes used the app's normal navigation controls.

## Desktop scenario matrix

Each row was exercised in light theme at 1440 × 900. Each listed slider went to its minimum and maximum and back to its representative default. The run checked initial Plotly SVG rendering, a change in the result signature after interaction, and opening the diagnostics and the appropriate explanation. The signature combined metrics, tables, interpretation, and Plotly trace data. An individual change can update a metric or interpretation while leaving the chart unchanged, such as a probability threshold applied to an unchanged distribution. The performance sample separately verified a change in Bayes chart data.

| Scenario | Controls | Min / max / default | Result update | Diagnostics and explanation |
| --- | ---: | --- | --- | --- |
| Vector operations | 4 | Pass | Pass | Pass |
| Matrix transformations | 3 | Pass | Pass | Pass |
| Eigenvectors | 3 | Pass | Pass | Pass |
| Conditional probability and Bayes' theorem | 3 | Pass | Pass | Pass |
| Descriptive statistics | 3 | Pass | Pass | Pass |
| Correlation | 2 | Pass | Pass | Pass |
| Normal | 3 | Pass | Pass | Pass |
| Binomial | 3 | Pass | Pass | Pass |
| Poisson | 2 | Pass | Pass | Pass |
| Derivatives and gradients | 2 | Pass | Pass | Pass |
| Gradient descent | 3 | Pass | Pass | Pass |
| Linear regression | 2 | Pass | Pass | Pass |
| Logistic regression | 1 | Pass | Pass | Pass |
| T-test | 2 | Pass | Pass | Pass |
| Confidence intervals | 2 | Pass | Pass | Pass |
| Customer similarity and segmentation | 1 | Pass | Pass | Pass |
| Customer churn probability | 3 | Pass | Pass | Pass |
| Marketing performance drivers | 1 | Pass | Pass | Pass |
| Demand and conversion forecasting | 3 | Pass | Pass | Pass |
| Saturation and marginal ROAS | 2 | Pass | Pass | Pass |
| Marketing budget allocation | 3 | Pass | Pass | Pass |
| Sales forecasting and purchase propensity | 2 | Pass | Pass | Pass |
| A/B testing decisions | 2 | Pass | Pass | Pass |

The browser reached all three sections from their homepage shortcuts, found all three learning paths, returned one catalog hit for `churn`, and displayed the empty state for a nonmatching query. Both saved lab selections were restored after section changes. The vector reset restored the default after a browser slider change. The final math, business, and responsive runs recorded zero error-level console entries and zero uncaught browser exceptions. No Streamlit exception widget interrupted those final journeys.

## Responsive and theme checks

The homepage, Bayes, and A/B testing were sampled at each size. At tablet and phone sizes, the sidebar was opened to navigate and collapsed before taking main-content measurements. Measurements compared viewport and document width, main area and main scroll width, metric clipping, and chart and expanded formula bounds. The A/B results table rendered at every size.

| Viewport | Page-level horizontal overflow | Bayes / A/B chart width | Observations |
| --- | --- | --- | --- |
| 1440 × 900 | None in samples | 631 / 631 px | Inputs and results alongside each other |
| 1366 × 768 | None in samples | 581 / 581 px | Inputs and results alongside each other |
| 768 × 1024 | None in samples | 448 / 448 px | Two-column results remained within the main area with sidebar closed |
| 390 × 844 | None in samples | 358 / 358 px | Controls and results stacked. A touch event opened the sidebar and changed the Bayes prior from 0.10 to 0.68 |
| 360 × 800 | None in samples | 328 / 328 px | Controls and results stacked. Expander and result bounds stayed within the page |

No sampled metric text was clipped. Full-width content can require vertical scrolling on phones and shorter laptop screens. This is browser viewport and touch emulation. Physical phones, tablets, and other browser engines were outside the run.

Light and dark samples included vector results and the dark Gradient descent screen. The native theme adapted the canvas, headings, widget labels, metrics, and sampled axis text. Sampled foreground/background contrast was 14.55:1 in light mode and 15.76:1 in dark mode. Prior light captions rendered at 60% opacity, yielding about 4.06:1 on white. The final candidate uses normal-contrast native text for those labels and instructions. Ratios use WCAG relative luminance and account for effective opacity. These are sampled contrasts, including axis text, and do not cover every widget state or series/background pairing.

## Accessibility observations

| Area | Evidence and remaining limits |
| --- | --- |
| Keyboard and focus order | Tab reached the homepage Mathematics Lab shortcut, and Enter opened the lab. Native range controls accepted Home, End, and arrow movement. Streamlit's Deploy button, menu, and heading permalink stops precede some product controls. Main content receives focus without a visible outline in the inspected path. |
| Visible focus | The browser reported focus-visible for the shortcut and reset button and a visible box-shadow focus style. The app's sampled focus stops do not establish sufficient contrast or visibility for every framework control. |
| Names and roles | Chrome's AX tree exposed section and module radio names, the Experiment combobox, and vector sliders. The slider names were duplicated by the framework, for example “A x A x,” but remained identifiable. |
| Charts and color | Dynamic text and numerical summaries accompany plots. Multi-trace scatter plots now differentiate lines by dash and markers by shape. Plotly's SVG chart did not expose a named chart image in the sampled accessibility tree. Data exploration through hover and the mode bar was outside the keyboard and assistive-technology evidence. |
| 200% browser zoom | Applied Chrome's native default zoom in the disposable profile. On a 1440 × 900 physical viewport, Chrome reported 720 CSS pixels and device-pixel ratio 2. Both Home and the Bayesian scenario, including the expanded formula and 439 px chart, fit without page overflow. |
| Limits | No screen-reader session, comprehensive focus-obscuration or focus-order audit, or exhaustive text, non-text contrast and target-size audit. Results are observations against relevant criteria, with no WCAG AA conformance claim. |

Relevant criteria include 1.1.1, 1.4.1, 1.4.3, 1.4.4, 1.4.10, 1.4.11, 2.1.1, 2.4.3, 2.4.7, 2.4.11, and 4.1.2. [W3C Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/)

## Performance

All values are milliseconds. Median is the middle value or the mean of the two middle values. p95 uses nearest rank, so the five-sample cold p95 is the maximum observed value. Measurements were made on the Windows machine above at 1440 × 900, with a clean Chrome profile and loopback. These are local latency measurements rather than network or hosting benchmarks.

| Measure | Samples | Median | p95 | Target |
| --- | ---: | ---: | ---: | --- |
| Fresh server process spawn to healthy HTTP response | 5 | 999 | 1,089 | Diagnostic |
| Fresh server process spawn to rendered, idle Home | 5 | 3,750 | 4,186 | Under 10,000. Met in all five runs |
| Browser reload to rendered, idle Home on the running server | 9 | 2,028 | 2,052 | Diagnostic |
| Warm Home shortcut to first vector chart SVG | 15 | 171 | 235 | Median under 1,000. Met |
| Bayes slider key event through updated metric | 20 | 138.5 | 154 | Median under 750. Met |
| Bayes slider through updated Plotly data with SVG present | 20 | 146.5 | 169 | End-to-end chart update, including the server round trip |

A new local server process on a separate port was used for each cold sample, with Chrome already running. OS and Python filesystem caches were not flushed. Chrome navigation was followed by polling for the expected heading or SVG and, for full Home readiness, the idle Streamlit script state. The navigation series was warmed with an initial vector chart load. Slider trials alternated between endpoints. Polling and protocol dispatch contribute to the measurements, and the chart timing does not isolate Plotly paint or GPU time. Chrome reported 98.9 MiB used JavaScript heap and 155.7 MiB total JavaScript heap after the run. This is per renderer JavaScript heap, not server or OS memory. No reliable server peak-memory sample was taken.

Raw samples in run order:

- Server health: 835, 876, 999, 1042, 1089
- Cold Home ready: 4186, 3439, 3750, 4149, 3717
- Initial render: 1905, 2052, 2015, 2042, 2028, 2021, 2048, 1996, 2051
- Warm navigation: 235, 178, 165, 158, 160, 176, 182, 178, 157, 183, 158, 177, 151, 171, 157
- Slider metric: 203, 142, 137, 138, 150, 154, 152, 151, 132, 113, 137, 129, 145, 118, 127, 139, 146, 137, 153, 134
- Chart update: 215, 152, 138, 149, 167, 168, 169, 153, 144, 127, 137, 138, 146, 133, 142, 154, 146, 147, 164, 141

No uncaught browser exception was recorded in the benchmark. Its aggregate browser log included loopback connection-refused entries while the harness stopped and switched among five cold servers. The final desktop, responsive, and screenshot browser runs each had empty error logs.

## Defects found and corrected

- A fresh-session Bayes browser run hit a Plotly validator reading `pandas.Series` before pandas finished initializing. The shared presentation module now imports the already installed pandas dependency synchronously and uses it for native result tables. Final fresh Chromium runs reached Bayes without that exception. No computation engine or dependency lock change was made.
- In Chromium, deleting the server-side experiment widget state could leave the previously mounted slider thumb at its old value. Reset now rotates the math slider identity. The browser verified that Vector operations returned to its default, and AppTest verifies both value recovery and repeated reset identities.
- Light-theme caption contrast measured about 4.06:1. Native regular text replaces the affected dimmed labels so they use the configured foreground color.
- Some multi-trace charts used the same line and marker shape with only color as a differentiator. Multi-trace scatter plots now use distinct dash patterns and markers. The regression test inspects the serialized vector traces.

## Release screenshots

Captured from the working application viewport in a disposable Chrome profile without browser chrome. Desktop captures use a taller 1440 × 1440 viewport for composition, separate from the 1440 × 900 validation run. The mobile image uses the 390 × 844 emulation. The product views use synthetic data.

- [Homepage](images/01-home.png), [Vector operations](images/02-vector-operations.png), [Bayesian probability](images/03-bayesian-probability.png), [Gradient descent](images/04-gradient-descent.png), [Linear regression](images/05-linear-regression.png)
- [Marketing budget allocation](images/06-budget-allocation.png), [Saturation and marginal ROAS](images/07-marginal-roas.png), [A/B testing](images/08-ab-testing.png), [Learning Paths](images/09-learning-paths.png)
- [Mobile](images/10-mobile.png), [Dark theme](images/11-dark-theme.png)

## Regression and security

- Full pytest suite: **161 passed in 14.69 s**. The previous 160 cases retained their coverage. One chart-style test was added, and the existing vector test now checks repeat-reset identity and value.
- `uv run --no-sync ruff check .`: passed.
- `uv lock --check --offline`: passed, 47 packages resolved.
- Git whitespace check: passed for tracked edits and new source, tests, and report. Windows emitted normal LF-to-CRLF conversion notices.
- pip-audit 2.10.1 against the final local environment: no known vulnerabilities reported by the advisory lookup.
- Gitleaks 8.30.1 reported no credential leaks in the reviewed source files.
- All 11 PNGs were visually inspected together, including the homepage, mobile screenshot, and dark image. The images show application content with synthetic values and no browser bookmarks, account details, credentials, unrelated tabs, or personal data. Pillow reported no ancillary metadata keys on the files.

## Changed files

- `src/math_lab/app.py`, `business.py`, `experience.py`, `labs.py`, and `presentation.py` for reset behavior, text legibility, table initialization, and trace styles.
- `tests/test_presentation.py` for repeat-reset and trace differentiation coverage, with the synthetic disclosure assertion following its new presentation.
- This validation report and the 11 PNG captures in `docs/images/`.

The numerical engine was unchanged during browser validation. The measurements were taken locally.
