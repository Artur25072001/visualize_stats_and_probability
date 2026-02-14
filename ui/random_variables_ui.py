"""
Random Variables UI components module.

This module provides Streamlit UI components for the random variables calculator,
including input forms, result displays, and educational visualizations for
PMF, CDF, and distribution statistics.

Uses Plotly for interactive visualizations that help students understand
discrete random variable concepts through visual representation.
"""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import List, Optional, Tuple, Dict, Union
import numpy as np

# Import core mathematical functions
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.random_variables import (
    calculate_pmf,
    calculate_cdf,
    expected_value,
    variance_discrete,
    standard_deviation,
    moment_generating,
    central_moment,
    binomial_pmf,
    poisson_pmf,
    geometric_pmf,
    uniform_discrete_pmf,
    hypergeometric_pmf,
    negative_binomial_pmf,
    distribution_summary,
)


def render_pmf_bar_chart(
    pmf: Dict[Union[int, float], float], title: str = "Probability Mass Function (PMF)"
) -> None:
    """
    Render an interactive bar chart for PMF visualization.

    Args:
        pmf: Dictionary mapping values to probabilities
        title: Chart title
    """
    fig = go.Figure()

    values = list(pmf.keys())
    probabilities = list(pmf.values())

    # Create bar chart
    fig.add_trace(
        go.Bar(
            x=values,
            y=probabilities,
            marker_color="#1f77b4",
            text=[f"{p:.4f}" for p in probabilities],
            textposition="outside",
            hovertemplate="x = %{x}<br>P(X = x) = %{y:.6f}<extra></extra>",
        )
    )

    # Update layout
    fig.update_layout(
        title=title,
        xaxis_title="Value (x)",
        yaxis_title="P(X = x)",
        showlegend=False,
        height=400,
        yaxis=dict(range=[0, max(probabilities) * 1.2]),
    )

    st.plotly_chart(fig, use_container_width=True)


def render_cdf_step_chart(
    cdf: Dict[Union[int, float], float],
    title: str = "Cumulative Distribution Function (CDF)",
) -> None:
    """
    Render a step plot for CDF visualization.

    Args:
        cdf: Dictionary mapping values to cumulative probabilities
        title: Chart title
    """
    fig = go.Figure()

    values = sorted(cdf.keys())
    cum_probs = [cdf[v] for v in values]

    # Create step plot by adding points before each jump
    x_steps = []
    y_steps = []

    # Start from 0
    if values:
        x_steps.append(values[0] - 0.5)
        y_steps.append(0)

    for i, (val, prob) in enumerate(zip(values, cum_probs)):
        # Horizontal line before jump
        if i > 0:
            x_steps.append(val)
            y_steps.append(cum_probs[i - 1])
        # Jump point
        x_steps.append(val)
        y_steps.append(prob)

    # Add step trace
    fig.add_trace(
        go.Scatter(
            x=x_steps,
            y=y_steps,
            mode="lines",
            line=dict(color="#ff7f0e", width=2, shape="hv"),
            name="CDF",
            hovertemplate="x = %{x}<br>F(x) = %{y:.4f}<extra></extra>",
        )
    )

    # Add markers at jump points
    fig.add_trace(
        go.Scatter(
            x=values,
            y=cum_probs,
            mode="markers",
            marker=dict(color="#ff7f0e", size=8),
            name="Jump Points",
            hovertemplate="x = %{x}<br>F(x) = %{y:.4f}<extra></extra>",
        )
    )

    # Update layout
    fig.update_layout(
        title=title,
        xaxis_title="Value (x)",
        yaxis_title="F(x) = P(X ≤ x)",
        showlegend=False,
        height=400,
        yaxis=dict(range=[0, 1.1]),
    )

    # Add horizontal line at y=1
    fig.add_hline(y=1, line_dash="dash", line_color="gray", opacity=0.5)

    st.plotly_chart(fig, use_container_width=True)


def render_pmf_cdf_comparison(
    pmf: Dict[Union[int, float], float], cdf: Dict[Union[int, float], float]
) -> None:
    """
    Render side-by-side PMF and CDF charts for comparison.

    Args:
        pmf: Dictionary mapping values to probabilities
        cdf: Dictionary mapping values to cumulative probabilities
    """
    fig = make_subplots(
        rows=1, cols=2, subplot_titles=("PMF: P(X = x)", "CDF: F(x) = P(X ≤ x)")
    )

    values = sorted(pmf.keys())
    probabilities = [pmf[v] for v in values]
    cum_probs = [cdf[v] for v in values]

    # PMF bar chart
    fig.add_trace(
        go.Bar(
            x=values,
            y=probabilities,
            marker_color="#1f77b4",
            text=[f"{p:.3f}" for p in probabilities],
            textposition="outside",
            name="PMF",
        ),
        row=1,
        col=1,
    )

    # CDF step plot
    x_steps = []
    y_steps = []
    if values:
        x_steps.append(values[0] - 0.5)
        y_steps.append(0)
    for i, (val, prob) in enumerate(zip(values, cum_probs)):
        if i > 0:
            x_steps.append(val)
            y_steps.append(cum_probs[i - 1])
        x_steps.append(val)
        y_steps.append(prob)

    fig.add_trace(
        go.Scatter(
            x=x_steps,
            y=y_steps,
            mode="lines",
            line=dict(color="#ff7f0e", width=2, shape="hv"),
            name="CDF",
        ),
        row=1,
        col=2,
    )

    fig.add_trace(
        go.Scatter(
            x=values,
            y=cum_probs,
            mode="markers",
            marker=dict(color="#ff7f0e", size=8),
            showlegend=False,
        ),
        row=1,
        col=2,
    )

    # Update layout
    fig.update_xaxes(title_text="Value (x)", row=1, col=1)
    fig.update_xaxes(title_text="Value (x)", row=1, col=2)
    fig.update_yaxes(
        title_text="P(X = x)", row=1, col=1, range=[0, max(probabilities) * 1.3]
    )
    fig.update_yaxes(title_text="F(x)", row=1, col=2, range=[0, 1.1])

    fig.update_layout(height=400, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)


def render_statistics_summary(summary: Dict[str, float]) -> None:
    """
    Render a formatted display of distribution statistics.

    Args:
        summary: Dictionary containing distribution statistics
    """
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Mean (μ)", f"{summary['mean']:.4f}")
        st.metric("Mode", f"{summary['mode']}")

    with col2:
        st.metric("Variance (σ²)", f"{summary['variance']:.4f}")
        st.metric("Median", f"{summary['median']}")

    with col3:
        st.metric("Std Dev (σ)", f"{summary['std_dev']:.4f}")
        st.metric("Skewness", f"{summary['skewness']:.4f}")

    # Interpretation
    st.markdown("### Interpretation")

    skewness = summary["skewness"]
    if abs(skewness) < 0.5:
        skew_interp = "approximately symmetric"
    elif skewness > 0:
        skew_interp = "right-skewed (tail extends to the right)"
    else:
        skew_interp = "left-skewed (tail extends to the left)"

    kurtosis = summary["kurtosis"]
    if abs(kurtosis) < 0.5:
        kurt_interp = "mesokurtic (similar to normal distribution)"
    elif kurtosis > 0:
        kurt_interp = "leptokurtic (heavier tails, more peaked)"
    else:
        kurt_interp = "platykurtic (lighter tails, flatter)"

    st.info(
        f"**Skewness ({skewness:.3f}):** The distribution is {skew_interp}.\n\n"
        f"**Kurtosis ({kurtosis:.3f}):** The distribution is {kurt_interp}."
    )


def render_custom_pmf_input() -> None:
    """
    Render UI for custom PMF input and analysis.
    """
    st.subheader("Custom Probability Distribution")
    st.markdown(
        """
    Define your own discrete probability distribution by entering values
    and their corresponding probabilities.
    """
    )

    # Input method selection
    input_method = st.radio(
        "Input Method",
        ["Manual Entry", "Load Example"],
        horizontal=True,
        key="pmf_input_method",
    )

    if input_method == "Load Example":
        example = st.selectbox(
            "Select Example Distribution",
            [
                "Fair Die",
                "Loaded Die",
                "Coin Flip (0 or 1)",
                "Sum of Two Dice",
                "Custom Example",
            ],
            key="pmf_example",
        )

        if example == "Fair Die":
            default_values = "1, 2, 3, 4, 5, 6"
            default_probs = "1/6, 1/6, 1/6, 1/6, 1/6, 1/6"
        elif example == "Loaded Die":
            default_values = "1, 2, 3, 4, 5, 6"
            default_probs = "0.1, 0.1, 0.1, 0.1, 0.1, 0.5"
        elif example == "Coin Flip (0 or 1)":
            default_values = "0, 1"
            default_probs = "0.5, 0.5"
        elif example == "Sum of Two Dice":
            default_values = "2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12"
            default_probs = (
                "1/36, 2/36, 3/36, 4/36, 5/36, 6/36, 5/36, 4/36, 3/36, 2/36, 1/36"
            )
        else:
            default_values = "0, 1, 2"
            default_probs = "0.25, 0.5, 0.25"
    else:
        default_values = ""
        default_probs = ""

    col1, col2 = st.columns(2)

    with col1:
        values_input = st.text_area(
            "Values (comma-separated)",
            value=default_values,
            height=100,
            help="Enter the possible values of the random variable, separated by commas",
            key="pmf_values_input",
        )

    with col2:
        probs_input = st.text_area(
            "Probabilities (comma-separated)",
            value=default_probs,
            height=100,
            help="Enter the corresponding probabilities, separated by commas. Can use fractions like '1/6'.",
            key="pmf_probs_input",
        )

    if st.button("Analyze Distribution", type="primary", key="analyze_custom_pmf"):
        try:
            # Parse values
            values = [float(v.strip()) for v in values_input.split(",") if v.strip()]

            # Parse probabilities (handle fractions)
            probs = []
            for p in probs_input.split(","):
                p = p.strip()
                if "/" in p:
                    num, denom = p.split("/")
                    probs.append(float(num) / float(denom))
                else:
                    probs.append(float(p))

            # Calculate PMF
            pmf, pmf_steps = calculate_pmf(values, probs)

            # Store in session state
            st.session_state["custom_pmf"] = pmf
            st.session_state["pmf_steps"] = pmf_steps

        except Exception as e:
            st.error(f"Error: {str(e)}")

    # Display results if available
    if "custom_pmf" in st.session_state:
        pmf = st.session_state["custom_pmf"]

        # Show PMF validation steps
        with st.expander("PMF Validation Steps", expanded=False):
            for step in st.session_state.get("pmf_steps", []):
                st.markdown(step)

        # Calculate CDF
        cdf, cdf_steps = calculate_cdf(pmf)

        # Calculate statistics
        summary, summary_steps = distribution_summary(pmf)

        # Display visualizations
        st.markdown("### Distribution Visualization")
        render_pmf_cdf_comparison(pmf, cdf)

        # Display statistics
        st.markdown("### Distribution Statistics")
        render_statistics_summary(summary)

        # Show calculation steps
        with st.expander("View Calculation Steps", expanded=False):
            tab1, tab2, tab3 = st.tabs(["CDF Calculation", "Statistics", "Moments"])

            with tab1:
                for step in cdf_steps:
                    st.markdown(step)

            with tab2:
                for step in summary_steps:
                    st.markdown(step)

            with tab3:
                mean, mean_steps = expected_value(pmf)
                st.markdown("**Expected Value:**")
                for step in mean_steps:
                    st.markdown(step)

                st.markdown("")
                var, var_steps = variance_discrete(pmf, mean)
                st.markdown("**Variance:**")
                for step in var_steps:
                    st.markdown(step)


def render_standard_distributions() -> None:
    """
    Render UI for standard discrete distributions.
    """
    st.subheader("Standard Discrete Distributions")
    st.markdown(
        """
    Explore common discrete probability distributions used in statistics
    and probability theory.
    """
    )

    # Distribution selection
    distribution = st.selectbox(
        "Select Distribution",
        [
            "Binomial",
            "Poisson",
            "Geometric",
            "Discrete Uniform",
            "Hypergeometric",
            "Negative Binomial",
        ],
        key="dist_select",
    )

    if distribution == "Binomial":
        _render_binomial_distribution()
    elif distribution == "Poisson":
        _render_poisson_distribution()
    elif distribution == "Geometric":
        _render_geometric_distribution()
    elif distribution == "Discrete Uniform":
        _render_uniform_distribution()
    elif distribution == "Hypergeometric":
        _render_hypergeometric_distribution()
    elif distribution == "Negative Binomial":
        _render_negative_binomial_distribution()


def _render_binomial_distribution() -> None:
    """Render UI for Binomial distribution."""
    st.markdown("### Binomial Distribution B(n, p)")
    st.markdown(
        """
    Models the number of successes in n independent Bernoulli trials.

    **Formula:** P(X = k) = C(n,k) · p^k · (1-p)^(n-k)

    **Applications:** Coin flips, quality control, survey responses
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        n = st.slider("n (number of trials)", 1, 100, 10, key="binom_n")
        p = st.slider("p (success probability)", 0.0, 1.0, 0.5, 0.01, key="binom_p")

        if st.button("Calculate", key="binom_calc"):
            pmf, steps = binomial_pmf(n, p)
            st.session_state["binom_pmf"] = pmf
            st.session_state["binom_steps"] = steps

    with col2:
        if "binom_pmf" in st.session_state:
            pmf = st.session_state["binom_pmf"]

            # PMF visualization
            fig = go.Figure()
            values = list(pmf.keys())
            probs = list(pmf.values())

            fig.add_trace(
                go.Bar(
                    x=values,
                    y=probs,
                    marker_color="#1f77b4",
                    hovertemplate="k = %{x}<br>P(X = k) = %{y:.6f}<extra></extra>",
                )
            )

            # Add mean line
            mean = n * p
            fig.add_vline(
                x=mean,
                line_dash="dash",
                line_color="red",
                annotation_text=f"μ = {mean:.2f}",
            )

            fig.update_layout(
                title=f"Binomial Distribution: n={n}, p={p}",
                xaxis_title="k (number of successes)",
                yaxis_title="P(X = k)",
                height=400,
            )

            st.plotly_chart(fig, use_container_width=True)

            # Statistics
            mean = n * p
            variance = n * p * (1 - p)
            std_dev = np.sqrt(variance)

            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{mean:.4f}")
            c2.metric("Variance", f"{variance:.4f}")
            c3.metric("Std Dev", f"{std_dev:.4f}")

    # Show calculation steps
    if "binom_steps" in st.session_state:
        with st.expander("Calculation Steps", expanded=False):
            for step in st.session_state["binom_steps"]:
                st.markdown(step)


def _render_poisson_distribution() -> None:
    """Render UI for Poisson distribution."""
    st.markdown("### Poisson Distribution Pois(λ)")
    st.markdown(
        """
    Models the number of events occurring in a fixed interval.

    **Formula:** P(X = k) = (λ^k · e^(-λ)) / k!

    **Applications:** Call center arrivals, radioactive decay, rare events
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        lambd = st.slider("λ (average rate)", 0.1, 20.0, 3.0, 0.1, key="pois_lambda")
        max_k = st.slider("Max k to display", 5, 50, 20, key="pois_max_k")

        if st.button("Calculate", key="pois_calc"):
            pmf, steps = poisson_pmf(lambd, max_k)
            st.session_state["pois_pmf"] = pmf
            st.session_state["pois_steps"] = steps

    with col2:
        if "pois_pmf" in st.session_state:
            pmf = st.session_state["pois_pmf"]

            # PMF visualization
            fig = go.Figure()
            values = list(pmf.keys())
            probs = list(pmf.values())

            fig.add_trace(
                go.Bar(
                    x=values,
                    y=probs,
                    marker_color="#2ca02c",
                    hovertemplate="k = %{x}<br>P(X = k) = %{y:.6f}<extra></extra>",
                )
            )

            # Add mean line
            fig.add_vline(
                x=lambd,
                line_dash="dash",
                line_color="red",
                annotation_text=f"λ = {lambd}",
            )

            fig.update_layout(
                title=f"Poisson Distribution: λ = {lambd}",
                xaxis_title="k (number of events)",
                yaxis_title="P(X = k)",
                height=400,
            )

            st.plotly_chart(fig, use_container_width=True)

            # Statistics
            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{lambd:.4f}")
            c2.metric("Variance", f"{lambd:.4f}")
            c3.metric("Std Dev", f"{np.sqrt(lambd):.4f}")

    # Show calculation steps
    if "pois_steps" in st.session_state:
        with st.expander("Calculation Steps", expanded=False):
            for step in st.session_state["pois_steps"]:
                st.markdown(step)


def _render_geometric_distribution() -> None:
    """Render UI for Geometric distribution."""
    st.markdown("### Geometric Distribution Geom(p)")
    st.markdown(
        """
    Models the number of trials needed to get the first success.

    **Formula:** P(X = k) = (1-p)^(k-1) · p

    **Applications:** Quality control (first defect), waiting times
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        p = st.slider("p (success probability)", 0.01, 1.0, 0.3, 0.01, key="geom_p")
        max_k = st.slider("Max k to display", 5, 50, 20, key="geom_max_k")

        if st.button("Calculate", key="geom_calc"):
            pmf, steps = geometric_pmf(p, max_k)
            st.session_state["geom_pmf"] = pmf
            st.session_state["geom_steps"] = steps

    with col2:
        if "geom_pmf" in st.session_state:
            pmf = st.session_state["geom_pmf"]

            # PMF visualization
            fig = go.Figure()
            values = list(pmf.keys())
            probs = list(pmf.values())

            fig.add_trace(
                go.Bar(
                    x=values,
                    y=probs,
                    marker_color="#d62728",
                    hovertemplate="k = %{x}<br>P(X = k) = %{y:.6f}<extra></extra>",
                )
            )

            # Add mean line
            mean = 1 / p
            fig.add_vline(
                x=mean,
                line_dash="dash",
                line_color="blue",
                annotation_text=f"μ = {mean:.2f}",
            )

            fig.update_layout(
                title=f"Geometric Distribution: p = {p}",
                xaxis_title="k (trial of first success)",
                yaxis_title="P(X = k)",
                height=400,
            )

            st.plotly_chart(fig, use_container_width=True)

            # Statistics
            mean = 1 / p
            variance = (1 - p) / (p**2)
            std_dev = np.sqrt(variance)

            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{mean:.4f}")
            c2.metric("Variance", f"{variance:.4f}")
            c3.metric("Std Dev", f"{std_dev:.4f}")

    # Show calculation steps
    if "geom_steps" in st.session_state:
        with st.expander("Calculation Steps", expanded=False):
            for step in st.session_state["geom_steps"]:
                st.markdown(step)


def _render_uniform_distribution() -> None:
    """Render UI for Discrete Uniform distribution."""
    st.markdown("### Discrete Uniform Distribution U(a, b)")
    st.markdown(
        """
    Assigns equal probability to each integer value from a to b.

    **Formula:** P(X = k) = 1/(b - a + 1)

    **Applications:** Fair dice, random selection, lottery
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        a = st.number_input("a (lower bound)", value=1, step=1, key="unif_a")
        b = st.number_input("b (upper bound)", value=6, step=1, key="unif_b")

        if b < a:
            st.error("b must be >= a")
        elif st.button("Calculate", key="unif_calc"):
            pmf, steps = uniform_discrete_pmf(int(a), int(b))
            st.session_state["unif_pmf"] = pmf
            st.session_state["unif_steps"] = steps

    with col2:
        if "unif_pmf" in st.session_state:
            pmf = st.session_state["unif_pmf"]

            # PMF visualization
            fig = go.Figure()
            values = list(pmf.keys())
            probs = list(pmf.values())

            fig.add_trace(
                go.Bar(
                    x=values,
                    y=probs,
                    marker_color="#9467bd",
                    hovertemplate="k = %{x}<br>P(X = k) = %{y:.6f}<extra></extra>",
                )
            )

            # Add mean line
            mean = (a + b) / 2
            fig.add_vline(
                x=mean,
                line_dash="dash",
                line_color="red",
                annotation_text=f"μ = {mean}",
            )

            fig.update_layout(
                title=f"Discrete Uniform Distribution: [{a}, {b}]",
                xaxis_title="k",
                yaxis_title="P(X = k)",
                height=400,
            )

            st.plotly_chart(fig, use_container_width=True)

            # Statistics
            n = b - a + 1
            mean = (a + b) / 2
            variance = (n**2 - 1) / 12
            std_dev = np.sqrt(variance)

            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{mean:.4f}")
            c2.metric("Variance", f"{variance:.4f}")
            c3.metric("Std Dev", f"{std_dev:.4f}")

    # Show calculation steps
    if "unif_steps" in st.session_state:
        with st.expander("Calculation Steps", expanded=False):
            for step in st.session_state["unif_steps"]:
                st.markdown(step)


def _render_hypergeometric_distribution() -> None:
    """Render UI for Hypergeometric distribution."""
    st.markdown("### Hypergeometric Distribution")
    st.markdown(
        """
    Models the number of successes in n draws without replacement.

    **Formula:** P(X = k) = C(K,k) · C(N-K, n-k) / C(N, n)

    **Applications:** Quality sampling, card games, population sampling
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        N = st.number_input(
            "N (population size)", min_value=1, value=50, step=1, key="hyper_N"
        )
        K = st.number_input(
            "K (successes in population)",
            min_value=0,
            max_value=int(N),
            value=10,
            step=1,
            key="hyper_K",
        )
        n = st.number_input(
            "n (number of draws)",
            min_value=0,
            max_value=int(N),
            value=5,
            step=1,
            key="hyper_n",
        )

        if st.button("Calculate", key="hyper_calc"):
            pmf, steps = hypergeometric_pmf(int(N), int(K), int(n))
            st.session_state["hyper_pmf"] = pmf
            st.session_state["hyper_steps"] = steps

    with col2:
        if "hyper_pmf" in st.session_state:
            pmf = st.session_state["hyper_pmf"]

            # PMF visualization
            fig = go.Figure()
            values = list(pmf.keys())
            probs = list(pmf.values())

            fig.add_trace(
                go.Bar(
                    x=values,
                    y=probs,
                    marker_color="#8c564b",
                    hovertemplate="k = %{x}<br>P(X = k) = %{y:.6f}<extra></extra>",
                )
            )

            # Add mean line
            mean = n * K / N
            fig.add_vline(
                x=mean,
                line_dash="dash",
                line_color="red",
                annotation_text=f"μ = {mean:.2f}",
            )

            fig.update_layout(
                title=f"Hypergeometric: N={N}, K={K}, n={n}",
                xaxis_title="k (successes drawn)",
                yaxis_title="P(X = k)",
                height=400,
            )

            st.plotly_chart(fig, use_container_width=True)

            # Statistics
            mean = n * K / N
            variance = n * K * (N - K) * (N - n) / (N**2 * (N - 1)) if N > 1 else 0
            std_dev = np.sqrt(variance)

            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{mean:.4f}")
            c2.metric("Variance", f"{variance:.4f}")
            c3.metric("Std Dev", f"{std_dev:.4f}")

    # Show calculation steps
    if "hyper_steps" in st.session_state:
        with st.expander("Calculation Steps", expanded=False):
            for step in st.session_state["hyper_steps"]:
                st.markdown(step)


def _render_negative_binomial_distribution() -> None:
    """Render UI for Negative Binomial distribution."""
    st.markdown("### Negative Binomial Distribution")
    st.markdown(
        """
    Models the number of failures before the r-th success.

    **Formula:** P(X = k) = C(k + r - 1, k) · p^r · (1-p)^k

    **Applications:** Quality control, repeated trials until r successes
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        r = st.number_input(
            "r (successes needed)", min_value=1, value=3, step=1, key="negbin_r"
        )
        p = st.slider("p (success probability)", 0.01, 1.0, 0.5, 0.01, key="negbin_p")
        max_k = st.slider("Max k to display", 5, 50, 20, key="negbin_max_k")

        if st.button("Calculate", key="negbin_calc"):
            pmf, steps = negative_binomial_pmf(int(r), p, max_k)
            st.session_state["negbin_pmf"] = pmf
            st.session_state["negbin_steps"] = steps

    with col2:
        if "negbin_pmf" in st.session_state:
            pmf = st.session_state["negbin_pmf"]

            # PMF visualization
            fig = go.Figure()
            values = list(pmf.keys())
            probs = list(pmf.values())

            fig.add_trace(
                go.Bar(
                    x=values,
                    y=probs,
                    marker_color="#e377c2",
                    hovertemplate="k = %{x}<br>P(X = k) = %{y:.6f}<extra></extra>",
                )
            )

            # Add mean line
            mean = r * (1 - p) / p
            fig.add_vline(
                x=mean,
                line_dash="dash",
                line_color="red",
                annotation_text=f"μ = {mean:.2f}",
            )

            fig.update_layout(
                title=f"Negative Binomial: r={r}, p={p}",
                xaxis_title="k (failures before r-th success)",
                yaxis_title="P(X = k)",
                height=400,
            )

            st.plotly_chart(fig, use_container_width=True)

            # Statistics
            mean = r * (1 - p) / p
            variance = r * (1 - p) / (p**2)
            std_dev = np.sqrt(variance)

            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{mean:.4f}")
            c2.metric("Variance", f"{variance:.4f}")
            c3.metric("Std Dev", f"{std_dev:.4f}")

    # Show calculation steps
    if "negbin_steps" in st.session_state:
        with st.expander("Calculation Steps", expanded=False):
            for step in st.session_state["negbin_steps"]:
                st.markdown(step)


def render_moment_calculator() -> None:
    """
    Render UI for calculating moments of a distribution.
    """
    st.subheader("Moment Calculator")
    st.markdown(
        """
    Calculate moments and central moments of a discrete distribution.
    Moments characterize the shape and properties of a distribution.
    """
    )

    # Use existing PMF if available
    if "custom_pmf" in st.session_state:
        pmf = st.session_state["custom_pmf"]
        st.info("Using the custom PMF defined above.")
    else:
        st.warning("Please define a custom PMF first (in the Custom PMF tab).")
        return

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Raw Moments E[X^k]")
        k_raw = st.selectbox("Select k", [1, 2, 3, 4, 5], key="moment_k")

        if st.button("Calculate Raw Moment", key="calc_raw_moment"):
            moment, steps = moment_generating(pmf, k_raw)
            st.metric(f"E[X^{k_raw}]", f"{moment:.6f}")

            with st.expander("Calculation Steps", expanded=True):
                for step in steps:
                    st.markdown(step)

    with col2:
        st.markdown("### Central Moments E[(X-μ)^k]")
        k_central = st.selectbox("Select k", [1, 2, 3, 4, 5], key="central_moment_k")

        if st.button("Calculate Central Moment", key="calc_central_moment"):
            moment, steps = central_moment(pmf, k_central)
            st.metric(f"E[(X-μ)^{k_central}]", f"{moment:.6f}")

            with st.expander("Calculation Steps", expanded=True):
                for step in steps:
                    st.markdown(step)


def render_random_variables_explorer() -> None:
    """
    Render the main random variables explorer UI component.

    This combines all random variable calculations into a unified interface
    with tabs for different operations.
    """
    st.subheader("Random Variables Explorer")
    st.markdown(
        """
    Explore discrete random variables, probability distributions, and their properties.
    """
    )

    # Create tabs for different calculations
    tab1, tab2, tab3 = st.tabs(["Custom PMF", "Standard Distributions", "Moments"])

    with tab1:
        render_custom_pmf_input()

    with tab2:
        render_standard_distributions()

    with tab3:
        render_moment_calculator()
