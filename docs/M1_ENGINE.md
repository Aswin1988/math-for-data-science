# M1 mathematical engine

The new `math_lab.core` modules are independent of Streamlit. This is a computation-only milestone; the M0 UI is unchanged. Import functions from the modules below with `PYTHONPATH=src`.

| Module | Public functions |
|---|---|
| linear_algebra | vector_operations, transform, eigenvectors |
| probability | conditional_probability, bayes |
| statistics | describe, correlation |
| distributions | normal, binomial, poisson |
| calculus | derivative, gradient |
| optimization | gradient_descent |
| regression | linear_regression, logistic_regression |
| hypothesis | welch_t_test, mean_confidence_interval |

Conventions: variance is sample variance (ddof=1); correlation is Pearson; normal returns PDF/CDF; binomial and Poisson return PMF/CDF; Bayes takes a prior, true-positive likelihood and false-positive likelihood. Derivatives use central differences and are approximate. Gradient descent uses a fixed learning rate and returns final point, objective history and a gradient-norm convergence flag, not a global-optimality guarantee. Regression accepts a 2D feature matrix and 1D targets and returns fitted scikit-learn estimators (logistic is binary and regularized by default). Welch's test is two-sided; the mean interval assumes independent observations and uses Student's t. Constant samples are rejected for the hypothesis functions as an MVP limitation. Extreme numeric magnitudes and ill-conditioned problems are not comprehensively supported.

Validation: 35 new tests passed in the build environment; 100% statement coverage for the nine new modules. This is not branch coverage or proof of general numerical correctness. Windows, the exact locked versions, full M0 integration and Ruff remain to be checked by the maintainer. No dependencies or existing files were changed. No remote actions were performed.
