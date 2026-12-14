import numpy as np
import pytest

from math_lab.core import (
    calculus,
    distributions,
    hypothesis,
    linear_algebra,
    optimization,
    probability,
    regression,
    statistics,
    validation,
)


def test_vectors():
    r = linear_algebra.vector_operations([1, 0], [1, 1])
    assert r['dot'] == 1
    assert r['cosine'] == pytest.approx(2 ** -0.5)
    np.testing.assert_array_equal(r['sum'], [2, 1])


def test_matrix():
    m = [[2, 0], [0, 3]]
    np.testing.assert_array_equal(linear_algebra.transform(m, [2, 1]), [4, 3])
    w, v = linear_algebra.eigenvectors(m)
    np.testing.assert_allclose(np.array(m) @ v, v @ np.diag(w))


def test_probability():
    assert probability.conditional_probability(.2, .5) == pytest.approx(.4)
    assert probability.bayes(.1, .9, .2) == pytest.approx(1 / 3)


def test_statistics():
    assert statistics.describe([1, 2, 3]) == {"mean": 2, "median": 2, "variance": 1, "std": 1}
    assert statistics.correlation([1, 2, 3], [3, 2, 1]) == pytest.approx(-1)


def test_distributions():
    assert distributions.normal(0) == pytest.approx((1 / np.sqrt(2 * np.pi), .5))
    assert distributions.binomial(1, 2, .5) == pytest.approx((.5, .75))
    assert distributions.poisson(0, 2) == pytest.approx((np.exp(-2), np.exp(-2)))
    assert distributions.poisson(0, 0) == (1, 1)
    assert distributions.binomial(4, 2, .5) == (0, 1)


def test_calculus():
    assert calculus.derivative(lambda x: x*x, 3) == pytest.approx(6)
    np.testing.assert_allclose(calculus.gradient(lambda x: x @ x, [2, 3]), [4, 6])


def test_optimization():
    x, h, converged = optimization.gradient_descent(lambda x: x @ x, lambda x: 2*x, [4])
    assert converged and abs(x[0]) < 1e-7 and h[-1] < h[0]
    _, _, converged = optimization.gradient_descent(
        lambda x: x @ x, lambda x: 2*x, [4], max_iter=1
    )
    assert not converged


def test_regression():
    x = [[0], [1], [2], [3]]
    model = regression.linear_regression(x, [1, 3, 5, 7])
    assert model.predict([[4]])[0] == pytest.approx(9)
    model = regression.logistic_regression(x, [0, 0, 1, 1])
    assert model.predict([[0], [3]]).tolist() == [0, 1]
    assert model.predict_proba([[0]])[0].sum() == pytest.approx(1)


def test_hypothesis():
    t, p = hypothesis.welch_t_test([1, 2, 3], [1, 2, 3])
    assert (t, p) == pytest.approx((0, 1))
    assert hypothesis.mean_confidence_interval([1, 2, 3]) == pytest.approx(
        (-0.4841377117, 4.4841377117)
    )


@pytest.mark.parametrize('fn,args', [
    (validation.array, ([],)), (validation.array, ([np.nan],)),
    (validation.probability, (1.1,)), (validation.positive, (0,)),
    (validation.integer, (True,)), (validation.integer, (-1,)),
    (linear_algebra.vector_operations, ([1], [1, 2])),
    (linear_algebra.vector_operations, ([0], [1])),
    (linear_algebra.transform, ([[1, 2]], [1])),
    (linear_algebra.eigenvectors, ([[1, 2]],)),
    (probability.conditional_probability, (.1, 0)),
    (probability.conditional_probability, (.7, .5)),
    (statistics.describe, ([1],)), (statistics.correlation, ([1, 1], [1, 2])),
    (distributions.normal, (0, np.nan)), (distributions.normal, (0, 0, 0)),
    (distributions.poisson, (1, -1)),
    (calculus.derivative, (lambda x: x, np.inf)),
    (calculus.derivative, (lambda x: np.nan, 0)),
    (optimization.gradient_descent, (lambda x: np.inf, lambda x: x, [1])),
    (optimization.gradient_descent, (lambda x: 0, lambda x: [1, 2], [1])),
    (optimization.gradient_descent, (lambda x: 0 if x[0] == 1 else np.inf,
                                     lambda x: [1], [1])),
    (regression.linear_regression, ([[1]], [1, 2])),
    (regression.logistic_regression, ([[1], [2]], [1, 1])),
    (hypothesis.welch_t_test, ([1, 1], [1, 2])),
    (hypothesis.mean_confidence_interval, ([1, 2], 1)),
])
def test_invalid(fn, args):
    with pytest.raises(ValueError):
        fn(*args)
