import numpy as np
from scipy import stats

from math_lab.core.validation import array, probability


def _sample(x):
    x = array(x)
    if x.size < 2 or np.ptp(x) == 0:
        raise ValueError("At least two nonconstant observations required")
    return x


def welch_t_test(a, b):
    a, b = _sample(a), _sample(b)
    r = stats.ttest_ind(a, b, equal_var=False)
    return float(r.statistic), float(r.pvalue)


def mean_confidence_interval(x, confidence=0.95):
    x = _sample(x)
    confidence = probability(confidence)
    if not 0 < confidence < 1:
        raise ValueError("Confidence must be strictly between 0 and 1")
    half = stats.t.ppf((1 + confidence) / 2, x.size - 1) * stats.sem(x)
    return float(x.mean() - half), float(x.mean() + half)
