"""Native Streamlit presentation shared by all scenarios."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def scenario_layout(input_summary, *, key_prefix=""):
    inputs, results = st.columns([1, 2], gap="medium")
    inputs.markdown("#### Input assumptions")
    inputs.write(input_summary)
    results.markdown("#### Simulation results")

    def slider(label, minimum, maximum, default, step=None):
        return inputs.slider(
            label, minimum, maximum, default, step=step, key=f"{key_prefix}{label}"
        )

    return slider, results


def number(value, format_spec=".4g"):
    """Format a scalar using the precision appropriate to its displayed quantity."""
    return format(value, format_spec)


def show_metrics(*metrics):
    # Each metric is a (label, formatted value) pair.
    for column, (label, value) in zip(st.columns(len(metrics)), metrics, strict=True):
        column.metric(label, value)


def show_table(rows):
    # Initialize pandas synchronously before Plotly or Streamlit processes arrays.
    st.table(pd.DataFrame(rows))


def diagnostics(**values):
    with st.expander("Numerical diagnostics"):
        st.write(values)


def plot(*traces, title, x, y, probability_axis=False, equal_axes=False, show_y_ticks=True):
    figure = go.Figure(traces)
    figure.update_layout(
        title=title,
        xaxis_title=x,
        yaxis_title=y,
        legend={"orientation": "h", "y": -0.22},
        margin={"l": 12, "r": 12, "t": 60, "b": 50},
        showlegend=len(traces) > 1,
    )
    figure.update_xaxes(automargin=True)
    figure.update_yaxes(automargin=True, showticklabels=show_y_ticks)
    if equal_axes:
        figure.update_yaxes(scaleanchor="x", scaleratio=1)
    if probability_axis:
        figure.update_yaxes(tickformat=".0%")
    for index, trace in enumerate(figure.data):
        if len(figure.data) > 1 and trace.type == "scatter":
            if "lines" in trace.mode:
                trace.line.dash = ("solid", "dash", "dot")[index % 3]
            if "markers" in trace.mode:
                trace.marker.symbol = ("circle", "square", "diamond")[index % 3]
        if trace.type in {"bar", "scatter"} and trace.hovertemplate is None:
            y_format = ".2%" if probability_axis else ".4~g"
            trace.hovertemplate = f"{x}: %{{x}}<br>{y}: %{{y:{y_format}}}"
    st.plotly_chart(figure, theme="streamlit")


def line(x, y, name):
    return go.Scatter(x=x, y=y, name=name, mode="lines")


def points(x, y, name):
    return go.Scatter(x=x, y=y, name=name, mode="markers")


def remember_selection(container, widget, label, options, key):
    """Keep a navigation choice even when Streamlit removes its hidden widget."""
    saved_key = f"saved_{key}"
    saved = st.session_state.get(saved_key)
    if key not in st.session_state:
        st.session_state[key] = saved if saved in options else options[0]

    def remember():
        st.session_state[saved_key] = st.session_state[key]

    return getattr(container, widget)(label, options, key=key, on_change=remember)
