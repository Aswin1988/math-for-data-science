"""Central module and experiment registry."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Module:
    name: str
    experiments: tuple[str, ...]


MODULES = (
    Module("Linear algebra", ("Vector operations", "Matrix transformations", "Eigenvectors")),
    Module("Probability", ("Conditional probability and Bayes' theorem",)),
    Module("Descriptive statistics", ("Descriptive statistics", "Correlation")),
    Module("Probability distributions", ("Normal", "Binomial", "Poisson")),
    Module("Calculus", ("Derivatives and gradients",)),
    Module("Optimization", ("Gradient descent",)),
    Module("Regression", ("Linear regression", "Logistic regression")),
    Module("Hypothesis testing", ("T-test", "Confidence intervals")),
)
