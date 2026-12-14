import numpy as np


def array(values, ndim=1):
    a = np.asarray(values, dtype=float)
    if a.ndim != ndim or not a.size or not np.isfinite(a).all():
        raise ValueError("Expected a nonempty finite array of the specified dimension")
    return a


def probability(p):
    if not 0 <= p <= 1:
        raise ValueError("Probability must be between 0 and 1")
    return float(p)


def positive(x):
    if not np.isfinite(x) or x <= 0:
        raise ValueError("Expected a positive finite value")
    return float(x)


def integer(n, minimum=0):
    if isinstance(n, (bool, np.bool_)) or not isinstance(n, (int, np.integer)) or n < minimum:
        raise ValueError("Expected an integer at least as large as the minimum")
    return int(n)
