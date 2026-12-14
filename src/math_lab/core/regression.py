import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression

from math_lab.core.validation import array


def _samples(x, y):
    x, y = array(x, 2), array(y)
    if len(x) != len(y) or len(y) < 2:
        raise ValueError("At least two paired observations required")
    return x, y


def linear_regression(x, y):
    x, y = _samples(x, y)
    return LinearRegression().fit(x, y)


def logistic_regression(x, y):
    x, y = _samples(x, y)
    if not np.array_equal(np.unique(y), [0, 1]):
        raise ValueError("Both binary classes 0 and 1 required")
    return LogisticRegression(solver="lbfgs", max_iter=1000).fit(x, y)
