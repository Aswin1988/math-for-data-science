# Data Science Mathematics Lab

**[Launch Live Demo](https://math-for-data-science.streamlit.app/)**

[![Open the app on Streamlit Community Cloud](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://math-for-data-science.streamlit.app/)

**Learn mathematics for data science by changing inputs and seeing how the results move.** Data Science Mathematics Lab is an interactive Python and Streamlit application with visual experiments in statistics, linear algebra, probability, calculus, optimization, and machine learning mathematics. Its Business Lab connects those ideas to synthetic cases in business analytics.

![Data Science Mathematics Lab homepage with shortcuts to Mathematics Lab, Business Lab, and Learning Paths](docs/images/01-home.png)

The lab is designed for **students** building intuition, **data analysts and data scientists** revisiting foundations, **educators** preparing demonstrations, and **business professionals** exploring how model assumptions affect results.

## What you can explore

- **Mathematics Lab** has 15 experiments in eight modules. Each includes interactive controls, numerical summaries, charts, a formula, and explanations and applications.
- **Business Lab** has eight simulations with explicit assumptions, metrics, and interpretations.
- **Learning Paths** has three guided sequences, a searchable catalog, and a mathematical glossary.

### Mathematics Lab

| Module | Experiments |
| --- | --- |
| Linear algebra | Vector operations, matrix transformations, eigenvectors |
| Probability | Conditional probability and Bayes' theorem |
| Descriptive statistics | Descriptive statistics, correlation |
| Probability distributions | Normal, binomial, and Poisson distributions |
| Calculus | Derivatives and gradients |
| Optimization | Gradient descent |
| Regression | Linear regression, logistic regression |
| Hypothesis testing | Welch's t-test, confidence intervals |

### Business Lab

1. Customer similarity and segmentation
2. Customer churn probability
3. Marketing performance drivers
4. Demand and conversion forecasting
5. Saturation and marginal return on ad spend (ROAS)
6. Marketing budget allocation
7. Sales forecasting and purchase propensity
8. A/B testing decisions

### Learning paths

| Path | Sequence |
| --- | --- |
| Foundations | Linear algebra → Probability → Descriptive statistics |
| Modeling | Distributions → Calculus → Optimization → Regression |
| Decision-making | Hypothesis testing → Business applications |

## Screenshots

![Bayesian probability experiment with prior and posterior probabilities, sliders, and a bar chart](docs/images/03-bayesian-probability.png)

![Marketing budget allocation simulator with channel inputs, allocation metrics, and a bar chart](docs/images/06-budget-allocation.png)

See the rest of the screenshot gallery, including mobile viewport emulation and dark theme, in the [browser validation report](docs/M6B3_VALIDATION.md#release-screenshots).

## Install and run

Install [Python 3.12](https://www.python.org/downloads/) and [uv](https://docs.astral.sh/uv/getting-started/installation/), then clone the repository and run the installation commands from its root.

```bash
git clone https://github.com/Aswin1988/math-for-data-science.git
cd math-for-data-science
```

### Windows PowerShell

```powershell
uv sync --locked --no-dev --python 3.12 --no-python-downloads
uv run --no-sync python -m streamlit run streamlit_app.py --server.address 127.0.0.1
```

### Linux and macOS

```bash
uv sync --locked --no-dev --python 3.12 --no-python-downloads
uv run --no-sync python -m streamlit run streamlit_app.py --server.address 127.0.0.1
```

Windows installation and local Chromium use were verified with Python 3.12.12. The reviewed application code passed automated CI on Windows and Ubuntu. macOS installation and browser behavior remain unverified.

### Quick start

Open `http://127.0.0.1:8501`, or use the port shown in your terminal. Choose **Mathematics Lab** and open **Conditional probability and Bayes' theorem**. Change the prior probability and see how the posterior changes. Expand **Mathematics and applications** to see the formula, or use **Reset experiment** to return to the defaults. The sidebar switches between labs and Learning Paths. Stop the local server with <kbd>Ctrl</kbd>+<kbd>C</kbd>.

## Architecture

The [root Streamlit entry point](streamlit_app.py) loads the application from `src/`. The Streamlit interface and Plotly charts call the independent `math_lab.core` engine, which uses NumPy, SciPy, and scikit-learn. Tests cover numerical references and UI behavior. The app requires no remote computation, external API credentials, or datastore. See [architecture](docs/ARCHITECTURE.md) and [the mathematical engine reference](docs/M1_ENGINE.md).

## Validation and performance

The Windows validation run passed **161 automated tests** and all **23 scenarios in desktop Chromium**. Responsive samples covered five emulated viewports, including 390 and 360 CSS pixels, and selected journeys were tested at 200% Chrome zoom. See [the validation evidence and limitations](docs/M6B3_VALIDATION.md).

| Windows loopback benchmark | Samples | Median | 95th percentile |
| --- | ---: | ---: | ---: |
| Cold server to rendered Home | 5 | 3.750 s | 4.186 s |
| Warm navigation to the vector chart | 15 | 171 ms | 235 ms |
| Slider to updated Bayes metric | 20 | 138.5 ms | 154 ms |

These are local measurements from Chrome and Python 3.12.12 on one Windows machine. See the [methodology and raw samples](docs/M6B3_VALIDATION.md#performance).

To run the local development checks:

```bash
uv sync --locked --python 3.12 --no-python-downloads
uv run --no-sync python -m pytest -q -rs
uv run --no-sync ruff check .
uv lock --check --offline
```

## Educational use and limitations

The lab uses seeded synthetic data and simplified assumptions. The simulations illustrate sensitivity, uncertainty, and tradeoffs. Applying a model to real decisions requires representative data, calibration, and validation appropriate to the problem. The browser evaluation used viewport and touch emulation. It establishes neither physical-device coverage nor accessibility conformance.

## Contributing and roadmap

Start with the [contribution guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md). Report vulnerabilities through the channel described in the [security policy](SECURITY.md). See the [roadmap](docs/ROADMAP.md) for project direction and the [changelog](CHANGELOG.md) for the release candidate.

## License and citation

The project is licensed under the [MIT License](LICENSE). [Third-party notices](THIRD_PARTY_NOTICES.md) document dependency licenses separately.

Cite **Data Science Mathematics Lab** using [CITATION.cff](CITATION.cff). Include the release tag or commit you actually used so readers can reproduce the example. Local installation is the supported distribution.
