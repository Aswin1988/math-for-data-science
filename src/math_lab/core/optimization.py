import numpy as np

from math_lab.core.validation import array, integer, positive


def gradient_descent(f, grad, start, learning_rate=0.1, max_iter=1000, tol=1e-8):
    x = array(start).copy()
    learning_rate, tol = positive(learning_rate), positive(tol)
    max_iter = integer(max_iter, 1)
    history = [float(f(x))]
    if not np.isfinite(history[0]):
        raise ValueError("Nonfinite objective")
    for _ in range(max_iter):
        g = array(grad(x))
        if g.shape != x.shape:
            raise ValueError("Gradient shape mismatch")
        if np.linalg.norm(g) <= tol:
            return x, np.array(history), True
        x = array(x - learning_rate * g)
        history.append(float(f(x)))
        if not np.isfinite(history[-1]):
            raise ValueError("Nonfinite objective")
    return x, np.array(history), bool(np.linalg.norm(array(grad(x))) <= tol)
