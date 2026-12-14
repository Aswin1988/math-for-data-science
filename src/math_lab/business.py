"""Synthetic business scenarios built on the mathematical engine."""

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
    plot,
    points,
    remember_selection,
    scenario_layout,
    show_metrics,
    show_table,
)

CASES = (
    "Customer similarity and segmentation",
    "Customer churn probability",
    "Marketing performance drivers",
    "Demand and conversion forecasting",
    "Saturation and marginal ROAS",
    "Marketing budget allocation",
    "Sales forecasting and purchase propensity",
    "A/B testing decisions",
)


def similarity(slider):
    weight = slider("Purchase frequency weight", 0.1, 3.0, 1.0)
    data = np.array([[1, 4], [2, 5], [5, 1], [4, 2]], dtype=float) * [weight, 1]
    scores = [linear_algebra.vector_operations(data[0], row)["cosine"] for row in data]
    st.metric("Similarity to customer B", number(scores[1], ".3f"))
    customers = ["A", "B", "C", "D"]
    closest_score = max(scores[1:])
    closest = ", ".join(name for name, score in zip(customers[1:], scores[1:], strict=True)
                        if np.isclose(score, closest_score, rtol=0, atol=1e-12))
    st.write(f"Among customers B, C, and D, the closest match to A is {closest} "
             f"at cosine similarity {closest_score:.3f}. A is the reference customer.")
    plot(go.Bar(x=customers, y=scores), title="Similarity to customer A",
         x="Synthetic customer", y="Cosine similarity")
    diagnostics(frequency_weight=weight, cosine_by_customer=dict(zip(customers, scores, strict=True)))


def churn(slider):
    prior = slider("Baseline churn probability", 0.01, 0.99, 0.10)
    sensitivity = slider("Alert sensitivity", 0.01, 0.99, 0.80)
    fp = slider("False positive rate", 0.01, 0.99, 0.20)
    posterior = probability.bayes(prior, sensitivity, fp)
    show_metrics(("Baseline churn", number(prior, ".1%")),
                 ("Churn given alert", number(posterior, ".1%")))
    st.write(f"Under the assumed rates, an alerted customer's churn probability is {posterior:.1%}. "
             f"The alert changes the baseline estimate by {(posterior-prior)*100:+.1f} percentage points.")
    plot(go.Bar(x=["Baseline", "After alert"], y=[prior, posterior]), title="Churn risk before and after",
         x="Evidence available", y="Churn probability", probability_axis=True)
    diagnostics(prior=prior, sensitivity=sensitivity, false_positive_rate=fp, posterior=posterior)


def drivers(slider):
    noise = slider("Noise level", 0.1, 10.0, 3.0)
    x = np.arange(1, 31)
    y = 2*x + noise*np.random.default_rng(42).normal(size=x.size)
    r = statistics.correlation(x, y)
    summary = statistics.describe(y)
    show_metrics(("Pearson correlation", number(r, ".3f")),
                 ("Mean outcome", number(summary["mean"])),
                 ("Outcome standard deviation", number(summary["std"])))
    show_table([{"Statistic": "Median", "Value": number(summary["median"])},
              {"Statistic": "Sample variance", "Value": number(summary["variance"])}])
    st.write(f"The generated activity and outcome have a sample correlation of {r:.3f}. "
             "Compare the spread around the trend as you raise the noise level.")
    plot(points(x, y, "Synthetic observations"), title="Activity and outcome",
         x="Marketing activity index", y="Synthetic outcome")
    diagnostics(correlation=r, **summary)


def demand(slider):
    n = slider("Visitors", 10, 500, 100)
    p = slider("Conversion probability", 0.01, 0.99, 0.10)
    rate = slider("Average daily arrivals", 1, 50, 12)
    k = list(range(n+1))
    arrivals = list(range(101))
    show_metrics(("Expected conversions", number(n*p, ".1f")), ("Expected daily arrivals", str(rate)))
    st.write(f"The first model averages {n*p:.1f} conversions across {n} visitors. "
             f"The separate arrival model averages {rate} arrivals per day.")
    plot(line(k, [distributions.binomial(i, n, p)[0] for i in k], "Conversion PMF"),
         title="Probability by conversion count", x="Conversions", y="Probability",
         probability_axis=True)
    plot(line(arrivals, [distributions.poisson(i, rate)[0] for i in arrivals], "Arrival PMF"),
         title="Probability by daily arrival count", x="Daily arrivals", y="Probability",
         probability_axis=True)
    diagnostics(expected_conversions=n*p, conversion_probability=p, expected_arrivals=rate)


def saturation(slider):
    spend = slider("Spend (synthetic units)", 1.0, 100.0, 20.0)
    scale = slider("Saturation scale", 5.0, 50.0, 20.0)

    def revenue(x):
        return 100*(1-np.exp(-x/scale))

    marginal = calculus.derivative(revenue, spend)
    estimated_revenue = float(revenue(spend))
    show_metrics(("Marginal ROAS", number(marginal, ".3f")),
                 ("Modeled revenue", number(estimated_revenue)))
    st.write(f"Near spend of {spend:g}, the curve gains about {marginal:.3f} revenue units "
             "per additional spend unit. The slope falls as spend increases in this model.")
    x = np.linspace(0, 100, 101)
    plot(line(x, revenue(x), "Revenue curve"),
         points([spend], [estimated_revenue], "Selected spend"), title="Revenue response to spend",
         x="Spend units", y="Modeled revenue units")
    diagnostics(spend=spend, revenue=estimated_revenue, marginal_roas=marginal)


def allocation_result(budget, a, b):
    """Optimize a two-channel concave quadratic under a fixed budget."""
    def loss(z):
        x = z[0]
        return -(a*x + b*(1-x) - x*x - (1-x)**2)

    def grad(z):
        return np.array([4*z[0]-2-a+b])

    point, _, _ = optimization.gradient_descent(loss, grad, [0.5], learning_rate=0.1)
    share = float(np.clip(point[0], 0, 1))
    return budget*share, budget*(1-share)


def allocation(slider):
    budget = slider("Budget units", 10, 1000, 100)
    a = slider("Channel A response", 0.1, 4.0, 2.0)
    b = slider("Channel B response", 0.1, 4.0, 1.0)
    x, y = allocation_result(budget, a, b)
    show_metrics(("Channel A allocation", number(x, ".2f")), ("Channel B allocation", number(y, ".2f")))
    st.write(f"The modeled optimum allocates {x/budget:.1%} to A and {y/budget:.1%} to B "
             f"within the fixed {budget}-unit budget.")
    plot(go.Bar(x=["A", "B"], y=[x, y]), title="Modeled budget by channel",
         x="Channel", y="Budget units")
    diagnostics(budget=budget, channel_a=x, channel_b=y)


def forecasting(slider):
    trend = slider("Sales trend", 0.1, 5.0, 2.0)
    score = slider("Engagement score", 0.0, 5.0, 2.5)
    rng = np.random.default_rng(42)
    x = np.arange(30).reshape(-1, 1)
    y = 50 + trend*x[:, 0] + rng.normal(0, 3, 30)
    model = regression.linear_regression(x, y)
    forecast = float(model.predict([[30]])[0])
    labels = np.array([0, 0, 1, 0, 1, 1])
    engagement = np.arange(6).reshape(-1, 1)
    clf = regression.logistic_regression(engagement, labels)
    propensity = float(clf.predict_proba([[score]])[0, 1])
    show_metrics(("Next-period sales", number(forecast, ".2f")),
                 ("Illustrative purchase propensity", number(propensity, ".1%")))
    st.write(f"The sales fit projects {forecast:.2f} units at period 30. The separate propensity "
             f"model assigns a {propensity:.1%} purchase probability at engagement {score:g}.")
    plot(points(x[:, 0], y, "Synthetic observations"),
         line(x[:, 0], model.predict(x), "Fitted sales"),
         points([30], [forecast], "Next-period estimate"), title="Sales trend and one-step estimate",
         x="Period index", y="Sales units")
    grid = np.linspace(0, 5, 51)
    plot(line(grid, clf.predict_proba(grid[:, None])[:, 1], "Fitted probability"),
         points([score], [propensity], "Selected score"), title="Purchase propensity by engagement",
         x="Engagement score", y="Purchase probability", probability_axis=True)
    diagnostics(next_period_sales=forecast, engagement_score=score, purchase_probability=propensity)


def ab_test(slider):
    n = slider("Observations per group", 10, 500, 100)
    lift = slider("Assumed mean difference", -5.0, 5.0, 1.0)
    rng = np.random.default_rng(42)
    a = rng.normal(20, 5, n)
    b = rng.normal(20+lift, 5, n)
    t, p = hypothesis.welch_t_test(a, b)
    groups = [("A", a), ("B", b)]
    intervals = {name: hypothesis.mean_confidence_interval(values) for name, values in groups}
    difference = float(b.mean() - a.mean())
    show_metrics(("Observed mean difference (B − A)", number(difference)),
                 ("Two-sided p-value", number(p)))
    show_table([{"Group": name, "Sample mean": number(values.mean()),
               "95% lower bound": number(intervals[name][0]),
               "95% upper bound": number(intervals[name][1])} for name, values in groups])
    st.write(f"The sample difference is {difference:.4g} units (B minus A). The p-value is {p:.4g} "
             "under the equal-means null. The table gives uncertainty for each group mean.")
    plot(go.Box(y=a, name="A"), go.Box(y=b, name="B"), title="Synthetic A/B test outcomes",
         x="Group", y="Outcome units")
    diagnostics(welch_t=t, p_value=p, observed_difference=difference, mean_intervals=intervals)


SCENARIOS = (
    (similarity,
     "Which customers have purchase profiles closest to a reference customer?",
     "Frequency weight scales the purchase frequency feature relative to the other feature.",
     "The influence of a feature can change who looks similar, which matters when exploring segments.",
     "Four synthetic profiles illustrate cosine similarity. There is no validated segmentation model."),
    (churn,
     "How much does a churn alert change a customer's estimated risk?",
     ("Baseline sets the prior. Sensitivity and false positive rate specify how often the alert fires "
      "for customers who churn and those who stay."),
     "Compare alert quality and base rates when evaluating whether a signal changes estimated risk.",
     "All rates are assumed. Risk estimation requires calibrated rates and representative data."),
    (drivers,
     "How does random variation affect the relationship between activity and outcomes?",
     "Noise level sets the standard deviation of the synthetic variation around a fixed trend.",
     "A visible relationship can motivate further investigation of what drives the outcome.",
     "The two series share a simulated trend. Observed correlation does not estimate incremental impact."),
    (demand,
     "How much variation might occur in conversion counts and daily demand?",
     ("Visitors and conversion probability define the binomial model. Average daily arrivals sets the "
      "rate of a separate Poisson model."),
     "The counts show how outcomes can vary around their averages in an illustrative planning exercise.",
     ("Conversions are independent at a fixed probability. Arrivals have a fixed rate. "
      "These are separate models with no seasonality or empirical forecast validation.")),
    (saturation,
     "How does the modeled return on an extra unit of spend change as spend rises?",
     "Spend sets the point on the curve. Saturation scale sets how quickly revenue approaches its ceiling.",
     "A return at the margin addresses a different budgeting question from average return across all spend.",
     "The revenue curve is assumed, with synthetic units and no fitted causal response."),
    (allocation,
     "How would a fixed budget be split under a two-channel diminishing-returns model?",
     "Budget sets the total available. The two response inputs set each channel's linear response term.",
     "The share comparison shows how modeled channel response can move the optimum toward one channel.",
     "The quadratic assumes separable channel responses and ignores capacity and operational constraints."),
    (forecasting,
     "What can simple sales trend and purchase propensity models illustrate?",
     "Sales trend controls synthetic growth. Engagement score evaluates the separate purchase model.",
     "Trend and propensity outputs can inform different questions about planning and customer behavior.",
     ("The data are synthetic. There is no holdout validation, sales prediction interval, "
      "or propensity calibration.")),
    (ab_test,
     "How much evidence does an A/B sample provide about a difference in means?",
     "Observations per group sets both sample sizes. Assumed mean difference shifts the generator for B.",
     "The observed difference gives a scale for discussing possible impact alongside statistical evidence.",
     ("Outcomes are continuous with independent samples. Practical importance needs a business threshold. "
      "The displayed intervals apply to individual means.")),
)


def render_business():
    st.title("Business Lab")
    case = remember_selection(st.sidebar, "selectbox", "Business case", CASES, "business_case")
    simulate, problem, inputs, implications, limitations = SCENARIOS[CASES.index(case)]
    st.subheader(case)
    st.write(problem)
    st.write("Synthetic educational simulation. Results depend on the stated assumptions.")
    slider, results = scenario_layout(inputs, key_prefix=f"business_{case}_")
    with results:
        simulate(slider)
    with st.expander("Business implications and model limitations"):
        st.markdown(f"**Potential business implications.** {implications}")
        st.markdown(f"**Model limitations.** {limitations}")
