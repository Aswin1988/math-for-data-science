"""Independent reference calculations and numerical invariants."""
import math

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


@pytest.mark.parametrize('matrix', [[[2, 1], [1, 3]], [[0, -1], [1, 0]], [[2, 0], [0, 2]]])
def test_eigen_residual(matrix):
    values, vectors = linear_algebra.eigenvectors(matrix)
    np.testing.assert_allclose(np.asarray(matrix) @ vectors, vectors * values, atol=1e-10)


@pytest.mark.parametrize('a,b,expected', [([1, 2], [2, 4], 1), ([1, 2], [-2, -4], -1),
                                         ([1, 0], [0, 1], 0)])
def test_cosine_reference(a, b, expected):
    assert linear_algebra.vector_operations(a, b)['cosine'] == pytest.approx(expected)


@pytest.mark.parametrize('prior,sensitivity,fp', [(0, .8, .2), (1, .8, .2),
                                                   (.1, .8, .2), (.5, .4, .4)])
def test_bayes_reference(prior, sensitivity, fp):
    expected = prior*sensitivity/(prior*sensitivity+(1-prior)*fp)
    actual = probability.bayes(prior, sensitivity, fp)
    assert 0 <= actual <= 1
    assert actual == pytest.approx(expected)


@pytest.mark.parametrize('p', [0, .01, .3, .99, 1])
def test_binomial_normalization(p):
    n = 12
    values = [distributions.binomial(k, n, p)[0] for k in range(n+1)]
    expected = [math.comb(n, k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    np.testing.assert_allclose(values, expected, atol=1e-12)
    assert sum(values) == pytest.approx(1)
    assert sum(k*v for k, v in enumerate(values)) == pytest.approx(n*p)


@pytest.mark.parametrize('rate', [0, .5, 5, 30])
def test_poisson_reference(rate):
    values = [distributions.poisson(k, rate)[0] for k in range(101)]
    expected = [math.exp(-rate)*rate**k/math.factorial(k) for k in range(101)]
    np.testing.assert_allclose(values, expected, atol=1e-12)
    assert sum(values) == pytest.approx(1, abs=1e-10)


@pytest.mark.parametrize('x,mean,std', [(0, 0, 1), (3, 2, .5), (-5, 1, 2)])
def test_normal_reference(x, mean, std):
    z = (x-mean)/std
    pdf, cdf = distributions.normal(x, mean, std)
    assert pdf == pytest.approx(math.exp(-z*z/2)/(std*math.sqrt(2*math.pi)))
    assert cdf == pytest.approx((1+math.erf(z/math.sqrt(2)))/2)


@pytest.mark.parametrize('x', [-5, 0, 5])
def test_derivative_reference(x):
    assert calculus.derivative(lambda t: t**3-2*t, x) == pytest.approx(3*x*x-2, abs=1e-7)


@pytest.mark.parametrize('lr', [.01, .1, .49])
def test_descent_monotone(lr):
    point, history, converged = optimization.gradient_descent(
        lambda x: float((x*x).sum()), lambda x: 2*x, [3, -4],
        learning_rate=lr, max_iter=3000)
    assert converged
    assert np.linalg.norm(point) < 1e-7
    assert np.all(np.diff(history) <= 1e-12)


@pytest.mark.parametrize('slope,intercept', [(-3, 2), (0, 4), (5, -1)])
def test_regression_exact(slope, intercept):
    x = np.arange(8).reshape(-1, 1)
    model = regression.linear_regression(x, intercept+slope*x[:, 0])
    assert model.coef_[0] == pytest.approx(slope, abs=1e-10)
    assert model.intercept_ == pytest.approx(intercept)
    assert model.predict([[10]])[0] == pytest.approx(intercept+10*slope)


def test_logistic_probabilities():
    model = regression.logistic_regression([[-3], [-1], [1], [3]], [0, 0, 1, 1])
    p = model.predict_proba([[-2], [0], [2]])
    np.testing.assert_allclose(p.sum(axis=1), 1)
    assert np.all((p >= 0) & (p <= 1))
    assert np.all(np.diff(p[:, 1]) > 0)


def test_welch_reference():
    t, p = hypothesis.welch_t_test([1, 2, 3], [2, 3, 4])
    assert t == pytest.approx(-math.sqrt(1.5))
    assert p == pytest.approx(.2878641347)


def test_interval_reference():
    lo, hi = hypothesis.mean_confidence_interval([1, 2, 3], .95)
    assert (lo, hi) == pytest.approx((-0.4841377117, 4.4841377117))
    narrow = hypothesis.mean_confidence_interval([1, 2, 3], .80)
    assert narrow[1]-narrow[0] < hi-lo


def test_statistics_translation():
    a = statistics.describe([1, 2, 4, 5])
    b = statistics.describe([11, 12, 14, 15])
    assert b['mean'] == pytest.approx(a['mean']+10)
    assert b['variance'] == pytest.approx(a['variance'])
    assert statistics.correlation([1, 2, 4], [7, 9, 13]) == pytest.approx(1)


@pytest.mark.parametrize('fn,args', [
    (validation.array, ([[1, 2]],)),
    (validation.array, ([float('inf')],)),
    (validation.probability, (-.01,)),
    (validation.probability, (float('nan'),)),
    (validation.positive, (float('inf'),)),
    (validation.integer, (1.5,)),
    (probability.bayes, (0, .5, 0)),
    (linear_algebra.vector_operations, ([1, 0], [0, 0])),
    (statistics.correlation, ([1, 2], [1, 2, 3])),
    (distributions.binomial, (-1, 5, .5)),
    (distributions.poisson, (1, float('nan'))),
    (calculus.gradient, (lambda x: x.sum(), [1], 0)),
    (hypothesis.mean_confidence_interval, ([1, 2, 3], 0)),
    (regression.logistic_regression, ([[1], [2]], [0, 2])),
])
def test_invalid_boundaries(fn, args):
    with pytest.raises(ValueError):
        fn(*args)
