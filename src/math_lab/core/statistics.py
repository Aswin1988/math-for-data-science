import numpy as np

from math_lab.core.validation import array


def describe(values):
    a = array(values)
    if a.size < 2:
        raise ValueError("At least two observations required for sample variance")
    return {"mean": float(a.mean()), "median": float(np.median(a)),
            "variance": float(a.var(ddof=1)), "std": float(a.std(ddof=1))}


def correlation(x, y):
    x, y = array(x), array(y)
    if x.size != y.size or x.size < 2 or np.ptp(x) == 0 or np.ptp(y) == 0:
        raise ValueError("Equal length nonconstant samples required")
    return float(np.corrcoef(x, y)[0, 1])
