# M2 interactive lab

The original 15 catalog entries remain unchanged. Bayes and conditional probability share a lab; derivatives and gradients share a lab. Eigenvectors, Welch's t-test and confidence intervals are separate labs. All M1 computation interfaces are reused. The matrix/eigenvector examples are 2D; eigenvectors use real symmetric matrices. Regression and inference examples use deterministic synthetic samples. The examples are educational, not business forecasts or causal estimates. Charts use Plotly and controls use Streamlit. Reset clears lab-specific widget state. No new dependencies or lockfile changes.

This patch replaces only `src/math_lab/app.py` and adds the renderer, tests, and this note. Run the complete test suite, Ruff, and lock check before committing. Browser behavior, actual Streamlit AppTest execution, exact locked versions and Windows remain to be verified locally. M3 business case studies are out of scope.
