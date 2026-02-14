"""
Random Variables Page - Streamlit Multi-page Application

This is the main page file for the Random Variables module of the
Probability Theory and Mathematical Statistics Dashboard.

The page follows the "Explorer Pattern" from the architecture:
- Control panel for distribution parameters
- PMF and CDF visualizations side by side
- Statistics summary with mean, variance, skewness, kurtosis
- Educational content in expandable sections

File naming convention: The "3_" prefix determines the page order in
Streamlit's navigation, and the emoji appears in the sidebar menu.
"""

import streamlit as st
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import UI components
from ui.random_variables_ui import (
    render_random_variables_explorer,
    render_pmf_bar_chart,
    render_cdf_step_chart,
    render_pmf_cdf_comparison,
    render_statistics_summary,
    render_custom_pmf_input,
    render_standard_distributions,
    render_moment_calculator,
)


def render_educational_content() -> None:
    """
    Render educational content about random variables.
    """
    st.header("Understanding Random Variables")

    with st.expander("What is a Random Variable?", expanded=False):
        st.markdown(
            """
        **Definition:** A random variable is a variable whose possible values are 
        outcomes of a random phenomenon. It maps outcomes from a sample space to 
        real numbers.

        **Types of Random Variables:**
        - **Discrete:** Takes countable values (e.g., number of heads in 3 coin flips)
        - **Continuous:** Takes any value in an interval (e.g., height, weight)

        **Key Concepts:**
        - The random variable X assigns a numerical value to each outcome
        - We study the probability distribution of X
        - The distribution tells us how likely each value is
        """
        )

    with st.expander("PMF and CDF Explained", expanded=False):
        st.markdown(
            """
        **Probability Mass Function (PMF):**
        - Denoted as P(X = x) or p(x)
        - Gives the probability that X takes the specific value x
        - Properties:
          - P(X = x) >= 0 for all x
          - Sum of all P(X = x) = 1

        **Cumulative Distribution Function (CDF):**
        - Denoted as F(x) or P(X <= x)
        - Gives the probability that X is less than or equal to x
        - Properties:
          - F(x) is non-decreasing
          - F(-infinity) = 0, F(+infinity) = 1
          - F(x) is right-continuous

        **Relationship:**
        - F(x) = P(X <= x) = Sum of P(X = k) for all k <= x
        - For discrete RVs, CDF is a step function
        """
        )

    with st.expander("Expected Value and Variance", expanded=False):
        st.markdown(
            """
        **Expected Value (Mean):**
        - E[X] = Sum of (x * P(X = x))
        - Represents the "center" of the distribution
        - The long-run average if we repeat the experiment many times

        **Variance:**
        - Var(X) = E[(X - mean)²] = E[X²] - (E[X])²
        - Measures how spread out the distribution is
        - Always non-negative

        **Standard Deviation:**
        - SD(X) = sqrt(Var(X))
        - Same units as X, easier to interpret

        **Properties:**
        - E[aX + b] = a*E[X] + b
        - Var(aX + b) = a² * Var(X)
        """
        )

    with st.expander("Moments and Shape", expanded=False):
        st.markdown(
            """
        **Raw Moments:**
        - k-th moment: E[X^k]
        - 1st moment = Mean
        - 2nd moment used in variance calculation

        **Central Moments:**
        - k-th central moment: E[(X - mean)^k]
        - 1st central moment = 0
        - 2nd central moment = Variance

        **Skewness:**
        - Measures asymmetry
        - = E[(X - mean)³] / SD³
        - Positive = right tail longer
        - Negative = left tail longer

        **Kurtosis:**
        - Measures tail heaviness
        - = E[(X - mean)³] / SD³ - 3
        - > 0 = heavier tails than normal
        - < 0 = lighter tails than normal
        """
        )


def render_distribution_comparison() -> None:
    """
    Render a comparison tool for different distributions.
    """
    st.header("Distribution Comparison Tool")
    st.markdown(
        """
    Compare different probability distributions side by side.
    """
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Distribution 1")
        dist1_type = st.selectbox(
            "Distribution Type",
            ["Binomial", "Poisson", "Geometric"],
            key="compare_dist1",
        )

        if dist1_type == "Binomial":
            n1 = st.slider("n", 1, 50, 10, key="comp_n1")
            p1 = st.slider("p", 0.0, 1.0, 0.5, 0.01, key="comp_p1")
            from core.random_variables import binomial_pmf

            pmf1, _ = binomial_pmf(n1, p1)
            label1 = f"Binomial({n1}, {p1})"
        elif dist1_type == "Poisson":
            lambda1 = st.slider("lambda", 0.1, 20.0, 5.0, 0.1, key="comp_l1")
            from core.random_variables import poisson_pmf

            pmf1, _ = poisson_pmf(lambda1)
            label1 = f"Poisson({lambda1})"
        else:  # Geometric
            p1 = st.slider("p", 0.01, 1.0, 0.3, 0.01, key="comp_p1_g")
            from core.random_variables import geometric_pmf

            pmf1, _ = geometric_pmf(p1)
            label1 = f"Geometric({p1})"

    with col2:
        st.subheader("Distribution 2")
        dist2_type = st.selectbox(
            "Distribution Type",
            ["Binomial", "Poisson", "Geometric"],
            key="compare_dist2",
        )

        if dist2_type == "Binomial":
            n2 = st.slider("n", 1, 50, 10, key="comp_n2")
            p2 = st.slider("p", 0.0, 1.0, 0.3, 0.01, key="comp_p2")
            from core.random_variables import binomial_pmf

            pmf2, _ = binomial_pmf(n2, p2)
            label2 = f"Binomial({n2}, {p2})"
        elif dist2_type == "Poisson":
            lambda2 = st.slider("lambda", 0.1, 20.0, 5.0, 0.1, key="comp_l2")
            from core.random_variables import poisson_pmf

            pmf2, _ = poisson_pmf(lambda2)
            label2 = f"Poisson({lambda2})"
        else:  # Geometric
            p2 = st.slider("p", 0.01, 1.0, 0.5, 0.01, key="comp_p2_g")
            from core.random_variables import geometric_pmf

            pmf2, _ = geometric_pmf(p2)
            label2 = f"Geometric({p2})"

    # Create comparison plot
    import plotly.graph_objects as go

    fig = go.Figure()

    # Get common x range
    all_keys = sorted(set(pmf1.keys()) | set(pmf2.keys()))

    # Add distribution 1
    fig.add_trace(
        go.Bar(
            x=list(pmf1.keys()),
            y=list(pmf1.values()),
            name=label1,
            marker_color="#1f77b4",
            opacity=0.7,
        )
    )

    # Add distribution 2
    fig.add_trace(
        go.Bar(
            x=list(pmf2.keys()),
            y=list(pmf2.values()),
            name=label2,
            marker_color="#ff7f0e",
            opacity=0.7,
        )
    )

    fig.update_layout(
        title="Distribution Comparison",
        xaxis_title="Value (x)",
        yaxis_title="P(X = x)",
        barmode="overlay",
        height=400,
    )

    st.plotly_chart(fig, use_container_width=True)

    # Compare statistics
    from core.random_variables import distribution_summary

    summary1, _ = distribution_summary(pmf1)
    summary2, _ = distribution_summary(pmf2)

    st.markdown("### Statistics Comparison")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(f"{label1} Mean", f"{summary1['mean']:.4f}")
        st.metric(f"{label2} Mean", f"{summary2['mean']:.4f}")

    with col2:
        st.metric(f"{label1} Variance", f"{summary1['variance']:.4f}")
        st.metric(f"{label2} Variance", f"{summary2['variance']:.4f}")

    with col3:
        st.metric(f"{label1} Skewness", f"{summary1['skewness']:.4f}")
        st.metric(f"{label2} Skewness", f"{summary2['skewness']:.4f}")


def render_quick_reference() -> None:
    """
    Render a quick reference guide in the sidebar.
    """
    with st.sidebar:
        st.markdown("---")
        st.header("Quick Reference")

        st.markdown("### Key Formulas")
        st.latex(r"E[X] = \sum x \cdot P(X=x)")
        st.latex(r"Var(X) = E[X^2] - (E[X])^2")
        st.latex(r"\sigma = \sqrt{Var(X)}")

        st.markdown("### Standard Distributions")
        st.markdown(
            """
        **Binomial(n, p):**
        - Mean: np
        - Var: np(1-p)

        **Poisson(lambda):**
        - Mean: lambda
        - Var: lambda

        **Geometric(p):**
        - Mean: 1/p
        - Var: (1-p)/p²
        """
        )

        st.markdown("### Tips")
        st.info(
            """
        - PMF must sum to 1
        - CDF is cumulative
        - Variance is always >= 0
        """
        )


def main():
    """
    Main function to render the Random Variables page.

    Sets up the page configuration and calls the UI component functions
    to create the complete page layout.
    """
    # Page configuration
    # Note: st.set_page_config must be the first Streamlit command
    st.set_page_config(
        page_title="Random Variables - Probability Dashboard",
        page_icon=":chart_with_upwards_trend:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Page title and introduction
    st.title("Random Variables")
    st.markdown(
        """
    Welcome to the **Random Variables Explorer**! This module helps you understand
    and analyze discrete random variables including:

    - **Custom PMFs**: Define your own probability distributions
    - **Standard Distributions**: Binomial, Poisson, Geometric, and more
    - **Statistics**: Mean, variance, skewness, kurtosis
    - **Moments**: Raw and central moments of distributions

    Each analysis includes step-by-step explanations and interactive visualizations.
    """
    )

    # Main explorer section
    render_random_variables_explorer()

    # Distribution comparison section
    st.markdown("---")
    render_distribution_comparison()

    # Educational content section
    st.markdown("---")
    render_educational_content()

    # Quick reference in sidebar
    render_quick_reference()

    # Footer
    st.markdown("---")
    st.markdown(
        """
    <div style="text-align: center; color: #666;">
        <p>Part of the <strong>Probability Theory and Mathematical Statistics Dashboard</strong></p>
        <p>Use the navigation in the sidebar to explore other topics.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
