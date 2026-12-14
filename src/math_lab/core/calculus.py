import numpy as np

from math_lab.core.validation import array, positive


def derivative(f, x, step=1e-5):
    step = positive(step)
    if not np.isfinite(x):
        raise ValueError("Point must be finite")
    result = float((f(x + step) - f(x - step)) / (2 * step))
    if not np.isfinite(result):
        raise ValueError("Nonfinite derivative")
    return result


def gradient(f, point, step=1e-5):
    p = array(point)
    step = positive(step)
    result = []
    for i in range(p.size):
        delta = np.zeros_like(p)
        delta[i] = step
        result.append((f(p + delta) - f(p - delta)) / (2 * step))
    return array(result)
