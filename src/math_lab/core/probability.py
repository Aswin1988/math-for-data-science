from math_lab.core.validation import probability


def conditional_probability(joint, given):
    joint, given = probability(joint), probability(given)
    if given == 0 or joint > given:
        raise ValueError("Invalid joint or conditioning probability")
    return joint / given


def bayes(prior, likelihood, false_positive):
    prior, likelihood, false_positive = map(probability, (prior, likelihood, false_positive))
    joint = prior * likelihood
    return conditional_probability(joint, joint + (1 - prior) * false_positive)
