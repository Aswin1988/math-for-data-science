# Data Science Mathematics Lab v1.0.0

Data Science Mathematics Lab is an interactive Python and Streamlit application for learning mathematics for data science and machine learning.

## Highlights

- Explore 15 mathematics experiments across eight modules, including linear algebra, probability, statistics, calculus, optimization, regression, and hypothesis testing.
- Apply the concepts in eight synthetic business analytics simulators, including churn, budget allocation, marginal return on ad spend, and A/B testing.
- Follow the Foundations, Modeling, and Decision-making paths or search the experiment catalog.
- Inspect labeled plots, formatted numerical results, and expandable explanations with formulas and assumptions.
- Run locally with Python 3.12 and uv. The [README](../README.md) includes setup and the [validation gallery](M6B3_VALIDATION.md#release-screenshots) shows 11 product views.

## Validation

The application passed 161 automated tests. Windows and Ubuntu CI passed for the reviewed application code. Desktop Chromium covered all 23 scenarios. The [validation report](M6B3_VALIDATION.md) documents responsive and keyboard samples, browser and accessibility limitations, and the local benchmark method.

| Local Windows loopback measure | Median | 95th percentile |
| --- | ---: | ---: |
| Cold process start to rendered home | 3.750 s | 4.186 s |
| Warm navigation to vector chart | 171 ms | 235 ms |
| Bayesian slider event to updated metric | 138.5 ms | 154 ms |

These measurements describe one Windows environment and do not establish hosted performance.

## Distribution and terms

Local installation is the supported distribution. The examples use synthetic data and simplified assumptions. See the [MIT License](../LICENSE), [third-party notices](../THIRD_PARTY_NOTICES.md), and [citation metadata](../CITATION.cff).
