"""Interactive lab renderers backed by the M1 numerical engine."""

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from math_lab.core import (
    calculus,
    distributions,
    hypothesis,
    linear_algebra,
    optimization,
    probability,
    regression,
    statistics,
)
from math_lab.presentation import (
    diagnostics,
    line,
    number,
    points,
    scenario_layout,
    show_metrics,
    show_table,
)
from math_lab.presentation import plot as chart


def vector(slider):
    ax = slider("A x", -5.0, 5.0, 2.0)
    ay = slider("A y", -5.0, 5.0, 1.0)
    bx = slider("B x", -5.0, 5.0, 1.0)
    by = slider("B y", -5.0, 5.0, 3.0)
    a, b = [ax, ay], [bx, by]
    try:
        r = linear_algebra.vector_operations(a, b)
    except ValueError as exc:
        st.warning(str(exc))
        st.write("Give both vectors a nonzero length to compare their directions.")
        diagnostics(vector_a=a, vector_b=b)
        return
    show_metrics(("Dot product", number(r["dot"])), ("Cosine similarity", number(r["cosine"])))
    vectors = [("A", a), ("B", b), ("A + B", r["sum"])]
    show_table([{"Vector": name, "x": number(v[0]), "y": number(v[1])} for name, v in vectors])
    angle = "an acute angle" if r["dot"] > 0 else "an obtuse angle" if r["dot"] < 0 else "a right angle"
    st.write(f"The vectors form {angle}. Cosine similarity compares direction.")
    chart(*(go.Scatter(x=[0, v[0]], y=[0, v[1]], mode="lines+markers", name=name)
            for name, v in vectors), title="Input vectors and their sum", x="Horizontal component",
          y="Vertical component", equal_axes=True)
    diagnostics(sum=r["sum"].tolist(), dot=r["dot"], cosine=r["cosine"])


def matrix(slider):
    a = slider("Horizontal scale", -3.0, 3.0, 1.5)
    b = slider("Shear", -2.0, 2.0, 0.5)
    d = slider("Vertical scale", -3.0, 3.0, 1.0)
    m = [[a, b], [0, d]]
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
    out = np.array([linear_algebra.transform(m, v) for v in square])
    show_table([{"Matrix row": i, "Column 1": number(row[0]), "Column 2": number(row[1])}
              for i, row in enumerate(m, start=1)])
    st.write(f"The top-right corner moves from (1, 1) to "
             f"({number(out[2, 0])}, {number(out[2, 1])}).")
    chart(line(square[:, 0], square[:, 1], "Original"),
          line(out[:, 0], out[:, 1], "Transformed"), title="Unit square before and after",
          x="Horizontal coordinate", y="Vertical coordinate", equal_axes=True)
    diagnostics(matrix=m, transformed_vertices=out.tolist())


def eigen(slider):
    a = slider("Diagonal a", -3.0, 3.0, 2.0)
    b = slider("Off-diagonal b", -2.0, 2.0, 1.0)
    d = slider("Diagonal d", -3.0, 3.0, 1.0)
    vals, vecs = linear_algebra.eigenvectors([[a, b], [b, d]])
    vals = np.real_if_close(vals)
    vecs = np.real_if_close(vecs)
    if np.iscomplexobj(vals) or np.iscomplexobj(vecs):
        raise ValueError("Unexpected complex eigenvectors for symmetric matrix.")
    show_table([{"Direction": i + 1, "Eigenvalue": number(vals[i]),
               "x": number(vecs[0, i]), "y": number(vecs[1, i])} for i in range(2)])
    st.write(f"The matrix scales the two displayed eigenvectors by {number(vals[0])} and "
             f"{number(vals[1])}. Negative factors reverse direction.")
    chart(*(go.Scatter(x=[0, vecs[0, i]], y=[0, vecs[1, i]],
                       mode="lines+markers", name=f"Eigenvector {i+1}") for i in range(2)),
          title="Eigenvector directions", x="Horizontal component", y="Vertical component",
          equal_axes=True)
    diagnostics(eigenvalues=vals.tolist(), eigenvectors_by_column=vecs.tolist())


def bayes(slider):
    prior = slider("Prior probability", 0.01, 0.99, 0.10, 0.01)
    sensitivity = slider("True positive rate", 0.01, 0.99, 0.90, 0.01)
    fp = slider("False positive rate", 0.01, 0.99, 0.20, 0.01)
    joint = prior * sensitivity
    evidence = joint + (1-prior)*fp
    conditional = probability.conditional_probability(joint, evidence)
    posterior = probability.bayes(prior, sensitivity, fp)
    st.metric("Posterior P(A|B)", f"{posterior:.2%}")
    show_metrics(("Prior", number(prior, ".2%")), ("Joint probability", number(joint, ".2%")),
                 ("Evidence probability", number(evidence, ".2%")))
    st.write(f"After observing a positive signal, the estimated chance of the event is {posterior:.2%}.")
    chart(go.Bar(x=["Prior", "Posterior"], y=[prior, posterior]), title="Updating a probability",
          x="Evidence available", y="Probability of the event", probability_axis=True)
    diagnostics(prior=prior, joint=joint, evidence=evidence, conditional=conditional,
                posterior=posterior)


def sample(mean=10.0, spread=2.0, n=100):
    return mean + spread * np.random.default_rng(42).normal(size=n)


def descriptive(slider):
    mean = slider("Sample location", 0.0, 30.0, 10.0)
    spread = slider("Sample scale", 0.1, 10.0, 2.0)
    n = slider("Sample size", 10, 500, 100)
    values = sample(mean, spread, n)
    summary = statistics.describe(values)
    show_metrics(("Mean", number(summary["mean"])), ("Median", number(summary["median"])),
                 ("Sample standard deviation", number(summary["std"])))
    st.write(f"Sample variance is {number(summary['variance'])} in squared observation units. "
             "The histogram shows where the sample is concentrated.")
    chart(go.Histogram(x=values), title="Distribution of synthetic observations",
          x="Observation", y="Count")
    diagnostics(**summary)


def correlation(slider):
    rho = slider("Population correlation", -1.0, 1.0, 0.7, 0.05)
    n = slider("Sample size", 10, 500, 100)
    rng = np.random.default_rng(42)
    x, noise = rng.normal(size=(2, n))
    y = rho*x + np.sqrt(max(0, 1-rho*rho))*noise
    r = statistics.correlation(x, y)
    st.metric("Sample Pearson r", number(r, ".4f"))
    st.write(f"The sample correlation is {r:.4f}. Values near zero indicate little linear "
             "association. A sample can differ from the population setting.")
    chart(points(x, y, "Paired observations"), title="Paired synthetic observations",
          x="First observation", y="Second observation")
    diagnostics(sample_correlation=r, population_correlation=rho)


def normal(slider):
    mean = slider("Mean", -5.0, 5.0, 0.0)
    std = slider("Standard deviation", 0.2, 5.0, 1.0)
    z = slider("Evaluation x", -10.0, 10.0, 1.0)
    x = np.linspace(mean-4*std, mean+4*std, 200)
    pdf, cdf = distributions.normal(x, mean, std)
    _, p = distributions.normal(z, mean, std)
    st.metric("P(X â‰¤ x)", f"{float(p):.4f}")
    st.write(f"Under this normal model, {float(p):.2%} of outcomes lie at or below {z:g}.")
    chart(line(x, pdf, "Density"), title="Normal density", x="Outcome", y="Probability density")
    chart(line(x, cdf, "Cumulative probability"), title="Normal cumulative probability",
          x="Outcome", y="Probability", probability_axis=True)
    diagnostics(evaluation=z, cumulative_probability=float(p))


def binomial(slider):
    n = slider("Trials", 1, 100, 20)
    p = slider("Success probability", 0.0, 1.0, 0.3, 0.01)
    k = slider("Successes (threshold)", 0, 100, 5)
    values = [distributions.binomial(i, n, p)[0] for i in range(n+1)]
    pmf, cdf = distributions.binomial(k, n, p)
    show_metrics(("Exactly at threshold", number(pmf, ".2%")),
                 ("At or below threshold", number(cdf, ".2%")))
    if k > n:
        st.write(f"{k} successes are impossible in {n} trials, so the cumulative probability is 100%.")
    else:
        st.write(f"There is a {cdf:.2%} chance of observing {k} or fewer successes in {n} trials.")
    chart(go.Bar(x=list(range(n+1)), y=values), title="Binomial probability by outcome",
          x="Number of successes", y="Probability", probability_axis=True)
    diagnostics(threshold=k, exact_probability=pmf, cumulative_probability=cdf)


def poisson(slider):
    rate = slider("Expected arrivals", 0.0, 30.0, 5.0)
    k = slider("Arrival threshold", 0, 100, 5)
    x = list(range(max(20, int(rate+6*np.sqrt(rate)))+1))
    pmf, cdf = distributions.poisson(k, rate)
    show_metrics(("Exactly at threshold", number(pmf, ".2%")),
                 ("At or below threshold", number(cdf, ".2%")))
    st.write(f"At an average rate of {rate:g} per interval, counts of {k} or fewer have "
             f"a combined probability of {cdf:.2%}.")
    chart(go.Bar(x=x, y=[distributions.poisson(i, rate)[0] for i in x]),
          title="Poisson probability by count", x="Arrivals per interval", y="Probability",
          probability_axis=True)
    diagnostics(threshold=k, exact_probability=pmf, cumulative_probability=cdf)


def quadratic(x):
    return float(np.sum(np.asarray(x)**2))


def derivatives(slider):
    x0 = slider("Point x", -5.0, 5.0, 2.0)
    y0 = slider("Point y", -5.0, 5.0, 1.0)
    slope = calculus.derivative(quadratic, x0)
    grad = calculus.gradient(quadratic, [x0, y0])
    show_metrics(("Derivative at x", number(slope)), ("Gradient along x", number(grad[0])),
                 ("Gradient along y", number(grad[1])))
    st.write(f"Near x = {x0:g}, the one-dimensional function changes at a rate of {slope:.4g} "
             "per unit of x. Each gradient component gives a separate local rate.")
    x = np.linspace(-5, 5, 100)
    chart(line(x, x*x, "f(x)"), line(x, x0*x0+slope*(x-x0), "Tangent"),
          title="Quadratic function and its tangent", x="Input x", y="Function value")
    diagnostics(derivative=slope, gradient=grad.tolist())


def descent(slider):
    start = slider("Start", -5.0, 5.0, 4.0)
    lr = slider("Learning rate", 0.01, 0.99, 0.15, 0.01)
    steps = slider("Iterations", 1, 100, 15)
    final, hist, converged = optimization.gradient_descent(
        quadratic, lambda x: 2*x, [start], learning_rate=lr, max_iter=steps)
    show_metrics(("Final x", number(final[0], ".6g")), ("Final loss", number(hist[-1], ".6g")),
                 ("Convergence", "Reached" if converged else "Not reached"))
    st.write(f"The objective changed from {hist[0]:.6g} to {hist[-1]:.6g}. Convergence "
             "means the final gradient norm met the solver tolerance.")
    chart(line(list(range(len(hist))), hist, "Loss"), title="Loss per gradient step",
          x="Iteration", y="Objective")
    diagnostics(final_point=final.tolist(), loss_history=hist.tolist(), converged=converged)


def linear(slider):
    slope = slider("True slope", -5.0, 5.0, 2.0)
    noise = slider("Noise scale", 0.0, 5.0, 1.0)
    x = np.linspace(0, 10, 80)
    y = 3+slope*x+noise*np.random.default_rng(42).normal(size=x.size)
    model = regression.linear_regression(x[:, None], y)
    fitted_slope = float(model.coef_[0])
    r_squared = model.score(x[:, None], y)
    show_metrics(("Fitted slope", number(fitted_slope)), ("Training R-squared", number(r_squared)))
    st.write(f"The fitted outcome changes by {fitted_slope:.4g} per unit increase in the feature. "
             "Training R² summarizes fit on the generated sample.")
    chart(points(x, y, "Synthetic observations"), line(x, model.predict(x[:, None]), "Fit"),
          title="Least-squares fit", x="Input feature", y="Observed or fitted outcome")
    diagnostics(slope=fitted_slope, intercept=float(model.intercept_), r_squared=r_squared)


def logistic(slider):
    slope = slider("True log-odds slope", 0.1, 3.0, 1.0)
    x = np.linspace(-4, 4, 120)
    p = 1/(1+np.exp(-slope*x))
    y = np.random.default_rng(42).binomial(1, p)
    model = regression.logistic_regression(x[:, None], y)
    coefficient = float(model.coef_[0, 0])
    st.metric("Fitted log-odds slope", number(coefficient))
    st.write(f"Each unit increase in the feature changes fitted log-odds by {coefficient:.4g}. "
             "The fitted probability curve shows what that means on the probability scale.")
    chart(points(x, y, "Synthetic labels"), line(x, p, "Generating probability"),
          line(x, model.predict_proba(x[:, None])[:, 1], "Fitted probability"),
          title="Binary outcomes and modeled probabilities", x="Input feature",
          y="Class 1 probability or observed outcome", probability_axis=True)
    diagnostics(coefficient=coefficient, intercept=float(model.intercept_[0]))


def ttest(slider):
    effect = slider("Group B mean shift", -3.0, 3.0, 0.5)
    n = slider("Observations per group", 5, 200, 40)
    rng = np.random.default_rng(42)
    a, b = rng.normal(size=(2, n))
    b += effect
    t, p = hypothesis.welch_t_test(a, b)
    show_metrics(("Welch t statistic", number(t)), ("Two-sided p-value", number(p)))
    st.write(f"The group B mean minus the group A mean is {b.mean() - a.mean():.4g}. "
             "Smaller p-values indicate greater incompatibility with equal means under the test assumptions.")
    chart(go.Box(y=a, name="A"), go.Box(y=b, name="B"), title="Outcomes by group",
          x="Synthetic group", y="Outcome")
    diagnostics(statistic=t, p_value=p)


def interval(slider):
    n = slider("Sample size", 5, 500, 40)
    confidence = slider("Confidence level", 0.80, 0.99, 0.95, 0.01)
    values = sample(10, 2, n)
    lo, hi = hypothesis.mean_confidence_interval(values, confidence)
    m = float(values.mean())
    show_metrics(("Sample mean", number(m)), ("Lower bound", number(lo)), ("Upper bound", number(hi)))
    st.write(f"The {confidence:.0%} interval spans {hi-lo:.4g} units. Under the model, "
             f"about {confidence:.0%} of intervals built this way would contain the true mean.")
    chart(go.Scatter(x=[lo, m, hi], y=[0, 0, 0], mode="lines+markers", name="Interval",
                     text=["Lower bound", "Sample mean", "Upper bound"],
                     hovertemplate="%{text}: %{x:.4~g}"),
          title=f"{confidence:.0%} confidence interval for the mean",
          x="Population mean estimate", y="", show_y_ticks=False)
    diagnostics(mean=m, lower=lo, upper=hi, confidence=confidence)


# Registry follows the original M0 catalog exactly.
LABS = {
    "Vector operations": (vector, r"a\cdot b=\sum_i a_i b_i", "Compare feature vectors.", "linear_algebra.vector_operations([2,1],[1,3])"),
    "Matrix transformations": (matrix, r"y=Ax", "Transform feature coordinates.", "linear_algebra.transform([[2,0],[0,1]],[1,2])"),
    "Eigenvectors": (eigen, r"Av=\lambda v", "Understand directions used in PCA.", "linear_algebra.eigenvectors([[2,1],[1,2]])"),
    "Conditional probability and Bayes' theorem": (bayes, r"P(A|B)=\frac{P(B|A)P(A)}{P(B)}", "Update a probability after evidence.", "probability.bayes(0.1,0.9,0.2)"),
    "Descriptive statistics": (descriptive, r"s^2=\frac{\sum_i(x_i-\bar x)^2}{n-1}", "Summarize campaign outcomes.", "statistics.describe([1,2,3])"),
    "Correlation": (correlation, r"r=\frac{\operatorname{cov}(X,Y)}{s_Xs_Y}", "Explore association, not causation.", "statistics.correlation([1,2,3],[3,2,1])"),
    "Normal": (normal, r"f(x)=\frac{e^{-(x-\mu)^2/(2\sigma^2)}}{\sigma\sqrt{2\pi}}", "Model continuous variability.", "distributions.normal(1,0,1)"),
    "Binomial": (binomial, r"P(X=k)={n\choose k}p^k(1-p)^{n-k}", "Model independent conversions with fixed probability.", "distributions.binomial(5,20,0.3)"),
    "Poisson": (poisson, r"P(X=k)=e^{-\lambda}\lambda^k/k!", "Model counts at a constant arrival rate.", "distributions.poisson(5,5)"),
    "Derivatives and gradients": (derivatives, r"f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}", "Estimate marginal changes.", "calculus.derivative(lambda x: x*x,2)"),
    "Gradient descent": (descent, r"x_{t+1}=x_t-\eta\nabla f(x_t)", "Explore iterative loss minimization.", "optimization.gradient_descent(lambda x: (x*x).sum(),lambda x: 2*x,[4])"),
    "Linear regression": (linear, r"\hat y=\beta_0+\beta_1x", "Fit a simple sales relationship.", "regression.linear_regression([[1],[2],[3]],[2,4,6]).coef_"),
    "Logistic regression": (logistic, r"p=\frac{1}{1+e^{-(\beta_0+\beta_1x)}}", "Estimate binary conversion probabilities.", "regression.logistic_regression([[0],[1],[2],[3]],[0,0,1,1]).coef_"),
    "T-test": (ttest, r"t=\frac{\bar x-\bar y}{\sqrt{s_x^2/n_x+s_y^2/n_y}}", "Compare two independent group means.", "hypothesis.welch_t_test([1,2,3],[2,3,4])"),
    "Confidence intervals": (interval, r"\bar x\pm t^*s/\sqrt{n}", "Quantify uncertainty in an estimated mean.", "hypothesis.mean_confidence_interval([1,2,3])"),
}


EXPLANATIONS = {
    "Vector operations": (
        "Vectors have magnitude and direction. Adding their components combines them.",
        "The x and y values are the two coordinates of each vector.",
        "Compare product feature profiles for a similarity search.",
        "Cosine similarity requires nonzero vectors and depends on feature scaling.",
    ),
    "Matrix transformations": (
        "A matrix maps vectors to new coordinates.",
        "Horizontal and vertical scale multiply x and y. Shear adds a multiple of y to x.",
        "Rescale two product features before displaying them together.",
        "This 2D map has one shear term. A zero scale can flatten the square.",
    ),
    "Eigenvectors": (
        "An eigenvector is a nonzero direction that the matrix scales, sometimes reversing its sign.",
        "Diagonal a and d act on their own coordinates. Off-diagonal b couples them.",
        "Find principal directions of variation in a product demand covariance matrix.",
        "The matrix is real and symmetric. Repeated eigenvalues allow multiple valid bases.",
    ),
    "Conditional probability and Bayes' theorem": (
        "Conditional probability measures the chance of an event given evidence. Bayes' theorem updates a prior when evidence arrives.",
        "Prior is the event's baseline chance. True and false positive rates are the chances of an alert with and without the event.",
        "Update an estimated fraud probability after a transaction triggers a rule.",
        "Evidence must have positive probability. Operational use requires calibrated rates.",
    ),
    "Descriptive statistics": (
        "Mean and median describe the center of a sample. Variance and standard deviation describe its spread.",
        "Location and scale set the generating normal mean and standard deviation. Sample size sets the number of observations.",
        "Summarize order values and variability across campaigns.",
        "The sample is seeded and normal. Sample variance divides by n minus one.",
    ),
    "Correlation": (
        "Pearson correlation measures the direction and strength of a linear association.",
        "Population correlation sets the generating association. Sample size sets the number of paired observations.",
        "Explore whether ad impressions and site visits move together.",
        "Correlation can miss nonlinear relationships, is sensitive to outliers, and cannot establish a causal effect.",
    ),
    "Normal": (
        "The normal distribution is a symmetric continuous model. Its density describes shape and its cumulative curve gives probabilities below a threshold.",
        "Mean sets the center, standard deviation sets the spread, and evaluation x is the threshold.",
        "Estimate the share of packages below a target weight if the process is plausibly normal.",
        "The distribution has unbounded support. The density chart shows a finite window.",
    ),
    "Binomial": (
        "The binomial distribution gives probabilities for the number of successes in a fixed set of trials.",
        "Trials sets the attempts, success probability applies to each attempt, and threshold is the count to evaluate.",
        "Model purchases among a fixed number of website visitors.",
        "The model assumes independent binary trials with constant success probability.",
    ),
    "Poisson": (
        "The Poisson distribution models the number of events within an interval.",
        "Expected arrivals is the average count per interval. Arrival threshold is the count to evaluate.",
        "Estimate the chance of at most a certain number of support tickets in an hour.",
        "The model assumes a stable rate and independent arrivals. The plot shows a finite count range.",
    ),
    "Derivatives and gradients": (
        "A derivative is a local rate of change. A gradient collects the partial derivatives along each input direction.",
        "Point x sets the tangent location on x squared. Together x and y set the gradient location on the two-variable quadratic.",
        "Estimate how modeled revenue changes locally with spending across channels.",
        "Central differences approximate slopes. A local rate may change away from the selected point.",
    ),
    "Gradient descent": (
        "Gradient descent steps opposite the gradient to seek a lower objective.",
        "Start sets the initial point, learning rate scales each step, and iterations caps the updates.",
        "Track training loss while fitting a predictive model.",
        "The demonstration uses a convex quadratic and a fixed learning rate. A small gradient can also occur away from a global minimum in other objectives.",
    ),
    "Linear regression": (
        "Linear regression fits a line by minimizing squared residuals.",
        "True slope sets the generating line's slope. Noise scale sets variation around it.",
        "Fit a baseline relationship between an activity measure and sales volume.",
        "The example has one feature and seeded noise. Training fit can overstate performance on future observations.",
    ),
    "Logistic regression": (
        "Logistic regression models the log-odds of a binary outcome as a linear function of its inputs.",
        "True log-odds slope controls how steeply the generating probability changes with the feature.",
        "Model the probability of purchase from engagement.",
        "The model is regularized and trained on synthetic labels. Its probabilities have no external calibration here.",
    ),
    "T-test": (
        "Welch's t-test compares two means while allowing the groups to have different variances.",
        "Group B mean shift changes its generating mean relative to A. Observations per group controls both sample sizes.",
        "Compare average order values in a randomized A/B test.",
        "The test assumes independent observations and approximately normal sample means. The p-value is calculated under the null model.",
    ),
    "Confidence intervals": (
        "A confidence interval uses sample variability to express uncertainty about the population mean.",
        "Sample size sets the number of observations. Confidence level sets the long-run coverage target.",
        "Estimate a range for average support handling time.",
        "The Student t interval assumes independent observations and is exact under normal sampling.",
    ),
}


def render(name, *, revision=0):
    fn, formula, application, code = LABS[name]
    concept, inputs, example, assumptions = EXPLANATIONS[name]
    st.subheader(name)
    st.write(concept)
    st.write("Educational model with illustrative parameters or synthetic data.")
    # A new widget identity makes the browser discard its previous slider values.
    slider, results = scenario_layout(inputs, key_prefix=f"lab_{revision}_" if revision else "lab_")
    with results:
        fn(slider)

    with st.expander("Mathematics and applications"):
        st.latex(formula)
        st.markdown(f"**Data science application.** {application}")
        st.markdown(f"**Business example.** {example}")
        st.markdown(f"**Assumptions and limitations.** {assumptions}")
        st.code(f"from math_lab.core import {code.split('.')[0]}\nprint({code})", language="python")
