import numpy as np
from scipy import stats

from math_lab.core.validation import integer, positive, probability


def normal(x, mean=0, std=1):
    std = positive(std)
    if not np.isfinite(mean) or not np.isfinite(x).all():
        raise ValueError("Inputs must be finite")
    return stats.norm.pdf(x, loc=mean, scale=std), stats.norm.cdf(x, loc=mean, scale=std)


def binomial(k, n, p):
    k, n, p = integer(k), integer(n), probability(p)
    return float(stats.binom.pmf(k, n, p)), float(stats.binom.cdf(k, n, p))


def poisson(k, rate):
    k = integer(k)
    if not np.isfinite(rate) or rate < 0:
        raise ValueError("Rate must be nonnegative and finite")
    return float(stats.poisson.pmf(k, rate)), float(stats.poisson.cdf(k, rate))
