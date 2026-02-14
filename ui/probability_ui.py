"""
Probability UI components module.

This module provides Streamlit UI components for the probability calculator,
including input forms, result displays, and educational visualizations.

Uses Plotly for interactive visualizations that help students understand
probability concepts through visual representation, including Venn diagrams
and probability tree diagrams.
"""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import List, Optional, Tuple
import numpy as np

# Import core mathematical functions
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.probability import (
    calculate_probability,
    complement_probability,
    intersection_probability,
    union_probability,
    conditional_probability,
    bayes_theorem,
    total_probability,
    check_independence,
    get_venn_diagram_data,
)


def render_event_probability() -> None:
    """
    Render the basic probability calculator with visual representation.

    This component allows users to calculate P(A) = favorable/total
    with a visual representation showing the ratio as a bar chart.
    """
    st.subheader("Basic Probability Calculator")
    st.markdown(
        """
    Calculate the probability of an event: P(A) = n(A) / n(S)
    """
    )

    col_input, col_results = st.columns([1, 2])

    with col_input:
        st.markdown("### Input Parameters")

        favorable = st.number_input(
            "Favorable Outcomes n(A)",
            min_value=0,
            max_value=1000000,
            value=3,
            step=1,
            help="Number of outcomes that satisfy the event",
        )

        total = st.number_input(
            "Total Outcomes n(S)",
            min_value=1,
            max_value=1000000,
            value=6,
            step=1,
            help="Total number of possible outcomes in the sample space",
        )

        calculate_clicked = st.button("Calculate Probability", type="primary")

    with col_results:
        st.markdown("### Results")

        if calculate_clicked:
            try:
                result, steps = calculate_probability(favorable, total)

                # Display the result prominently
                st.markdown(f"### Result: **P(A) = {result:.4f}** ({result*100:.2f}%)")

                # Display step-by-step breakdown
                with st.expander("Step-by-Step Calculation", expanded=True):
                    for step in steps:
                        if step.startswith("**") and step.endswith("**"):
                            st.markdown(step)
                        elif step == "":
                            st.markdown("")
                        else:
                            st.markdown(step)

                # Visual representation
                st.markdown("### Visual Representation")
                _render_probability_bar(favorable, total, result)

            except ValueError as e:
                st.error(f"**Error:** {str(e)}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")
        else:
            st.info(
                "Enter parameters and click 'Calculate Probability' to see results."
            )


def _render_probability_bar(favorable: int, total: int, probability: float) -> None:
    """
    Create a bar chart visualization showing favorable vs total outcomes.

    Args:
        favorable: Number of favorable outcomes
        total: Total number of outcomes
        probability: Calculated probability
    """
    fig = go.Figure()

    # Create bar chart
    categories = ["Favorable (A)", "Unfavorable (A')"]
    values = [favorable, total - favorable]
    colors = ["#2ca02c", "#d62728"]

    fig.add_trace(
        go.Bar(
            x=categories,
            y=values,
            marker_color=colors,
            text=values,
            textposition="auto",
            hovertemplate="%{y} outcomes<extra></extra>",
        )
    )

    # Update layout
    fig.update_layout(
        title=f"Probability: {favorable}/{total} = {probability:.4f}",
        xaxis_title="Outcome Type",
        yaxis_title="Number of Outcomes",
        showlegend=False,
        height=300,
    )

    # Add probability annotation
    fig.add_annotation(
        x=0.5,
        y=max(values) * 1.1,
        text=f"P(A) = {probability:.4f} ({probability*100:.2f}%)",
        xref="paper",
        yref="y",
        showarrow=False,
        font=dict(size=16, color="#1f77b4"),
    )

    st.plotly_chart(fig, use_container_width=True)


def render_venn_diagram(p_a: float, p_b: float, p_intersection: float) -> None:
    """
    Render an interactive Venn diagram using Plotly shapes.

    This visualization shows:
    - Event A and B as overlapping circles
    - Intersection area highlighted
    - Probabilities displayed in each region

    Args:
        p_a: Probability of event A
        p_b: Probability of event B
        p_intersection: Probability of A∩B
    """
    # Calculate all regions
    venn_data = get_venn_diagram_data(p_a, p_b, p_intersection)

    # Create figure
    fig = go.Figure()

    # Circle parameters
    # Circle A centered at (-0.4, 0), Circle B centered at (0.4, 0)
    # Radius chosen to create appropriate overlap
    center_a = (-0.35, 0)
    center_b = (0.35, 0)
    radius = 0.5

    # Draw Circle A (Event A)
    theta = np.linspace(0, 2 * np.pi, 100)
    circle_a_x = center_a[0] + radius * np.cos(theta)
    circle_a_y = center_a[1] + radius * np.sin(theta)

    fig.add_trace(
        go.Scatter(
            x=circle_a_x,
            y=circle_a_y,
            fill="toself",
            fillcolor="rgba(31, 119, 180, 0.3)",
            line=dict(color="#1f77b4", width=3),
            name="Event A",
            hoverinfo="name",
        )
    )

    # Draw Circle B (Event B)
    circle_b_x = center_b[0] + radius * np.cos(theta)
    circle_b_y = center_b[1] + radius * np.sin(theta)

    fig.add_trace(
        go.Scatter(
            x=circle_b_x,
            y=circle_b_y,
            fill="toself",
            fillcolor="rgba(255, 127, 14, 0.3)",
            line=dict(color="#ff7f0e", width=3),
            name="Event B",
            hoverinfo="name",
        )
    )

    # Add labels and probabilities
    # Only A region (left side of circle A, outside intersection)
    fig.add_annotation(
        x=center_a[0] - 0.25,
        y=0,
        text=f"<b>Only A</b><br>P = {venn_data['only_a']:.4f}",
        showarrow=False,
        font=dict(size=14, color="#1f77b4"),
    )

    # Only B region (right side of circle B, outside intersection)
    fig.add_annotation(
        x=center_b[0] + 0.25,
        y=0,
        text=f"<b>Only B</b><br>P = {venn_data['only_b']:.4f}",
        showarrow=False,
        font=dict(size=14, color="#ff7f0e"),
    )

    # Intersection region (center)
    fig.add_annotation(
        x=0,
        y=0,
        text=f"<b>A∩B</b><br>P = {venn_data['intersection']:.4f}",
        showarrow=False,
        font=dict(size=14, color="#2ca02c"),
    )

    # Neither region (outside both circles)
    fig.add_annotation(
        x=0,
        y=-0.9,
        text=f"<b>Neither A nor B</b><br>P = {venn_data['neither']:.4f}",
        showarrow=False,
        font=dict(size=14, color="#7f7f7f"),
    )

    # Add event labels above circles
    fig.add_annotation(
        x=center_a[0],
        y=0.7,
        text="<b>Event A</b>",
        showarrow=False,
        font=dict(size=16, color="#1f77b4"),
    )

    fig.add_annotation(
        x=center_b[0],
        y=0.7,
        text="<b>Event B</b>",
        showarrow=False,
        font=dict(size=16, color="#ff7f0e"),
    )

    # Update layout
    fig.update_layout(
        title="Venn Diagram: Events A and B",
        xaxis=dict(
            showgrid=False,
            showticklabels=False,
            zeroline=False,
            range=[-1.2, 1.2],
        ),
        yaxis=dict(
            showgrid=False,
            showticklabels=False,
            zeroline=False,
            range=[-1.2, 1.0],
        ),
        height=450,
        showlegend=False,
        plot_bgcolor="white",
    )

    # Add summary statistics
    summary_text = (
        f"P(A) = {p_a:.4f} | P(B) = {p_b:.4f} | "
        f"P(A∪B) = {venn_data['union']:.4f} | P(A∩B) = {p_intersection:.4f}"
    )
    fig.add_annotation(
        x=0,
        y=-1.1,
        text=summary_text,
        xref="paper",
        yref="y",
        showarrow=False,
        font=dict(size=12, color="#333"),
    )

    st.plotly_chart(fig, use_container_width=True)


def render_tree_diagram(
    prior_probs: List[float],
    conditional_probs: List[float],
    labels: Optional[List[str]] = None,
) -> None:
    """
    Render a probability tree diagram for the Law of Total Probability.

    This visualization shows:
    - Branches representing different scenarios (B₁, B₂, B₃, ...)
    - Conditional probabilities on branches
    - Final probabilities at leaf nodes

    Args:
        prior_probs: List of prior probabilities [P(B₁), P(B₂), ...]
        conditional_probs: List of conditional probabilities [P(A|B₁), P(A|B₂), ...]
        labels: Optional labels for the partition events
    """
    n_branches = len(prior_probs)

    # Generate default labels if not provided
    if labels is None:
        labels = [f"B{i+1}" for i in range(n_branches)]

    # Create figure
    fig = go.Figure()

    # Tree structure parameters
    root_x = 0
    root_y = 0.5
    level1_x = 0.3
    level2_x = 0.7

    # Calculate y positions for first level branches
    y_spacing = 0.8 / (n_branches - 1) if n_branches > 1 else 0
    level1_y_positions = [0.9 - i * y_spacing for i in range(n_branches)]

    # Draw main trunk
    fig.add_trace(
        go.Scatter(
            x=[root_x, root_x],
            y=[root_y, root_y],
            mode="markers",
            marker=dict(size=15, color="#333"),
            hoverinfo="skip",
        )
    )

    # Draw first level branches (partition events)
    for i in range(n_branches):
        # Draw branch line
        fig.add_trace(
            go.Scatter(
                x=[root_x, level1_x],
                y=[root_y, level1_y_positions[i]],
                mode="lines",
                line=dict(color="#1f77b4", width=2),
                hoverinfo="skip",
            )
        )

        # Add node at end of branch
        fig.add_trace(
            go.Scatter(
                x=[level1_x],
                y=[level1_y_positions[i]],
                mode="markers+text",
                marker=dict(size=12, color="#1f77b4"),
                text=[labels[i]],
                textposition="middle right",
                hoverinfo="skip",
            )
        )

        # Add probability label on branch
        mid_x = (root_x + level1_x) / 2
        mid_y = (root_y + level1_y_positions[i]) / 2
        fig.add_annotation(
            x=mid_x,
            y=mid_y + 0.03,
            text=f"P({labels[i]}) = {prior_probs[i]:.3f}",
            showarrow=False,
            font=dict(size=10, color="#1f77b4"),
        )

        # Draw second level branches (A and A' from each B_i)
        # Branch for A given B_i
        leaf_y_a = level1_y_positions[i] + 0.08
        leaf_y_not_a = level1_y_positions[i] - 0.08

        # P(A|B_i) branch
        p_a_given_bi = conditional_probs[i]
        p_not_a_given_bi = 1 - p_a_given_bi

        # Calculate joint probabilities
        p_a_and_bi = prior_probs[i] * p_a_given_bi
        p_not_a_and_bi = prior_probs[i] * p_not_a_given_bi

        # Draw A branch
        fig.add_trace(
            go.Scatter(
                x=[level1_x, level2_x],
                y=[level1_y_positions[i], leaf_y_a],
                mode="lines",
                line=dict(color="#2ca02c", width=2),
                hoverinfo="skip",
            )
        )

        # Add A node
        fig.add_trace(
            go.Scatter(
                x=[level2_x],
                y=[leaf_y_a],
                mode="markers+text",
                marker=dict(size=10, color="#2ca02c"),
                text=["A"],
                textposition="middle right",
                hoverinfo="skip",
            )
        )

        # Add conditional probability on A branch
        mid_x2 = (level1_x + level2_x) / 2
        mid_y2 = (level1_y_positions[i] + leaf_y_a) / 2
        fig.add_annotation(
            x=mid_x2,
            y=mid_y2 + 0.02,
            text=f"P(A|{labels[i]}) = {p_a_given_bi:.3f}",
            showarrow=False,
            font=dict(size=9, color="#2ca02c"),
        )

        # Add joint probability at leaf
        fig.add_annotation(
            x=level2_x + 0.05,
            y=leaf_y_a,
            text=f"= {p_a_and_bi:.4f}",
            showarrow=False,
            font=dict(size=10, color="#2ca02c"),
        )

        # Draw A' branch
        fig.add_trace(
            go.Scatter(
                x=[level1_x, level2_x],
                y=[level1_y_positions[i], leaf_y_not_a],
                mode="lines",
                line=dict(color="#d62728", width=2),
                hoverinfo="skip",
            )
        )

        # Add A' node
        fig.add_trace(
            go.Scatter(
                x=[level2_x],
                y=[leaf_y_not_a],
                mode="markers+text",
                marker=dict(size=10, color="#d62728"),
                text=["A'"],
                textposition="middle right",
                hoverinfo="skip",
            )
        )

        # Add conditional probability on A' branch
        mid_y2_not = (level1_y_positions[i] + leaf_y_not_a) / 2
        fig.add_annotation(
            x=mid_x2,
            y=mid_y2_not - 0.02,
            text=f"P(A'|{labels[i]}) = {p_not_a_given_bi:.3f}",
            showarrow=False,
            font=dict(size=9, color="#d62728"),
        )

        # Add joint probability at leaf
        fig.add_annotation(
            x=level2_x + 0.05,
            y=leaf_y_not_a,
            text=f"= {p_not_a_and_bi:.4f}",
            showarrow=False,
            font=dict(size=10, color="#d62728"),
        )

    # Calculate total probability P(A)
    total_p_a = sum(prior_probs[i] * conditional_probs[i] for i in range(n_branches))

    # Add title and summary
    fig.update_layout(
        title=dict(
            text=f"Probability Tree Diagram<br><sub>Total P(A) = {total_p_a:.4f}</sub>",
            x=0.5,
        ),
        xaxis=dict(
            showgrid=False,
            showticklabels=False,
            zeroline=False,
            range=[-0.1, 1.1],
        ),
        yaxis=dict(
            showgrid=False,
            showticklabels=False,
            zeroline=False,
            range=[-0.1, 1.1],
        ),
        height=500,
        showlegend=False,
        plot_bgcolor="white",
    )

    # Add root label
    fig.add_annotation(
        x=root_x - 0.05,
        y=root_y,
        text="<b>Start</b>",
        showarrow=False,
        font=dict(size=12, color="#333"),
        xanchor="right",
    )

    st.plotly_chart(fig, use_container_width=True)


def render_probability_calculator() -> None:
    """
    Render the main probability calculator UI component.

    This combines all probability calculations into a unified interface
    with tabs for different operations.
    """
    st.subheader("Probability Calculator")
    st.markdown(
        """
    Perform various probability calculations with step-by-step explanations.
    """
    )

    # Create tabs for different calculations
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Basic Probability",
            "Set Operations",
            "Conditional Probability",
            "Bayes' Theorem",
            "Total Probability",
        ]
    )

    with tab1:
        _render_basic_probability_tab()

    with tab2:
        _render_set_operations_tab()

    with tab3:
        _render_conditional_probability_tab()

    with tab4:
        _render_bayes_theorem_tab()

    with tab5:
        _render_total_probability_tab()


def _render_basic_probability_tab() -> None:
    """Render the basic probability calculation tab."""
    st.markdown("### Basic Probability P(A) = n(A)/n(S)")

    col1, col2 = st.columns([1, 1])

    with col1:
        favorable = st.number_input(
            "Favorable Outcomes (n(A))",
            min_value=0,
            value=3,
            key="basic_favorable",
        )
        total = st.number_input(
            "Total Outcomes (n(S))",
            min_value=1,
            value=6,
            key="basic_total",
        )

        if st.button("Calculate", key="basic_calc"):
            try:
                result, steps = calculate_probability(favorable, total)
                st.session_state["basic_result"] = result
                st.session_state["basic_steps"] = steps
            except Exception as e:
                st.error(str(e))

    with col2:
        if "basic_result" in st.session_state:
            st.metric("P(A)", f"{st.session_state['basic_result']:.4f}")

    if "basic_steps" in st.session_state:
        with st.expander("Step-by-Step", expanded=True):
            for step in st.session_state["basic_steps"]:
                st.markdown(step)

    # Complement probability
    st.markdown("---")
    st.markdown("### Complement Probability P(A') = 1 - P(A)")

    p_a_comp = st.slider(
        "P(A)",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.01,
        key="complement_p_a",
    )

    if st.button("Calculate Complement", key="comp_calc"):
        result, steps = complement_probability(p_a_comp)
        st.metric("P(A')", f"{result:.4f}")
        with st.expander("Step-by-Step", expanded=True):
            for step in steps:
                st.markdown(step)


def _render_set_operations_tab() -> None:
    """Render the set operations tab (intersection, union)."""
    st.markdown("### Set Operations: Intersection and Union")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Intersection P(A∩B)")
        st.markdown("Probability that both A and B occur.")

        p_a_int = st.slider("P(A)", 0.0, 1.0, 0.5, key="int_p_a")
        p_b_int = st.slider("P(B)", 0.0, 1.0, 0.5, key="int_p_b")
        independent = st.checkbox("Events are independent", value=True, key="int_indep")

        p_b_given_a = None
        if not independent:
            p_b_given_a = st.slider("P(B|A)", 0.0, 1.0, 0.5, key="int_p_b_given_a")

        if st.button("Calculate Intersection", key="int_calc"):
            try:
                result, steps = intersection_probability(
                    p_a_int, p_b_int, independent, p_b_given_a
                )
                st.metric("P(A∩B)", f"{result:.4f}")
                with st.expander("Step-by-Step", expanded=True):
                    for step in steps:
                        st.markdown(step)
            except Exception as e:
                st.error(str(e))

    with col2:
        st.markdown("#### Union P(A∪B)")
        st.markdown("Probability that A or B (or both) occur.")

        p_a_union = st.slider("P(A)", 0.0, 1.0, 0.5, key="union_p_a")
        p_b_union = st.slider("P(B)", 0.0, 1.0, 0.4, key="union_p_b")
        p_int_union = st.slider(
            "P(A∩B)", 0.0, min(p_a_union, p_b_union), 0.2, key="union_p_int"
        )

        if st.button("Calculate Union", key="union_calc"):
            try:
                result, steps = union_probability(p_a_union, p_b_union, p_int_union)
                st.metric("P(A∪B)", f"{result:.4f}")
                with st.expander("Step-by-Step", expanded=True):
                    for step in steps:
                        st.markdown(step)

                # Show Venn diagram
                st.markdown("#### Venn Diagram")
                render_venn_diagram(p_a_union, p_b_union, p_int_union)
            except Exception as e:
                st.error(str(e))


def _render_conditional_probability_tab() -> None:
    """Render the conditional probability tab."""
    st.markdown("### Conditional Probability P(A|B) = P(A∩B)/P(B)")
    st.markdown(
        """
    The probability of A occurring given that B has already occurred.
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        p_a_and_b = st.slider(
            "P(A∩B) - Probability of both A and B",
            0.0,
            1.0,
            0.3,
            key="cond_p_int",
        )
        p_b = st.slider(
            "P(B) - Probability of B",
            p_a_and_b,  # P(A∩B) cannot exceed P(B)
            1.0,
            0.5,
            key="cond_p_b",
        )

        if st.button("Calculate P(A|B)", key="cond_calc"):
            try:
                result, steps = conditional_probability(p_a_and_b, p_b)
                st.session_state["cond_result"] = result
                st.session_state["cond_steps"] = steps
            except Exception as e:
                st.error(str(e))

    with col2:
        if "cond_result" in st.session_state:
            st.metric("P(A|B)", f"{st.session_state['cond_result']:.4f}")

            # Visual representation
            fig = go.Figure()
            fig.add_trace(
                go.Bar(
                    x=["P(B)", "P(A∩B)"],
                    y=[p_b, p_a_and_b],
                    marker_color=["#1f77b4", "#2ca02c"],
                    text=[f"{p_b:.3f}", f"{p_a_and_b:.3f}"],
                    textposition="auto",
                )
            )
            fig.update_layout(
                title="Conditional Probability Visualization",
                height=250,
                showlegend=False,
            )
            st.plotly_chart(fig, use_container_width=True)

    if "cond_steps" in st.session_state:
        with st.expander("Step-by-Step", expanded=True):
            for step in st.session_state["cond_steps"]:
                st.markdown(step)

    # Independence check
    st.markdown("---")
    st.markdown("### Check Independence")
    st.markdown("Two events are independent if P(A∩B) = P(A) × P(B)")

    col1, col2, col3 = st.columns(3)
    with col1:
        p_a_ind = st.slider("P(A)", 0.0, 1.0, 0.5, key="ind_p_a")
    with col2:
        p_b_ind = st.slider("P(B)", 0.0, 1.0, 0.5, key="ind_p_b")
    with col3:
        max_int = min(p_a_ind, p_b_ind)
        p_int_ind = st.slider("P(A∩B)", 0.0, max_int, max_int / 2, key="ind_p_int")

    if st.button("Check Independence", key="ind_check"):
        is_indep, steps = check_independence(p_a_ind, p_b_ind, p_int_ind)
        if is_indep:
            st.success("✓ Events A and B are INDEPENDENT")
        else:
            st.warning("✗ Events A and B are DEPENDENT")
        with st.expander("Details", expanded=True):
            for step in steps:
                st.markdown(step)


def _render_bayes_theorem_tab() -> None:
    """Render the Bayes' theorem tab."""
    st.markdown("### Bayes' Theorem")
    st.latex(r"P(A|B) = \frac{P(B|A) \times P(A)}{P(B)}")
    st.markdown(
        """
    Bayes' theorem allows us to 'reverse' conditional probabilities.
    It's fundamental to Bayesian statistics and machine learning.
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        p_b_given_a = st.slider(
            "P(B|A) - Likelihood",
            0.0,
            1.0,
            0.8,
            key="bayes_p_b_given_a",
        )
        p_a = st.slider(
            "P(A) - Prior probability",
            0.0,
            1.0,
            0.1,
            key="bayes_p_a",
        )
        p_b = st.slider(
            "P(B) - Evidence",
            0.01,
            1.0,
            0.2,
            key="bayes_p_b",
        )

        if st.button("Apply Bayes' Theorem", key="bayes_calc"):
            try:
                result, steps = bayes_theorem(p_b_given_a, p_a, p_b)
                st.session_state["bayes_result"] = result
                st.session_state["bayes_steps"] = steps
            except Exception as e:
                st.error(str(e))

    with col2:
        if "bayes_result" in st.session_state:
            result = st.session_state["bayes_result"]
            st.metric("P(A|B) - Posterior", f"{result:.4f}")

            # Show how belief changed
            fig = go.Figure()
            fig.add_trace(
                go.Bar(
                    x=["Prior P(A)", "Posterior P(A|B)"],
                    y=[p_a, result],
                    marker_color=["#1f77b4", "#2ca02c"],
                    text=[f"{p_a:.3f}", f"{result:.3f}"],
                    textposition="auto",
                )
            )
            fig.update_layout(
                title="Bayesian Update: How Evidence Changed Belief",
                height=250,
                showlegend=False,
            )
            st.plotly_chart(fig, use_container_width=True)

    if "bayes_steps" in st.session_state:
        with st.expander("Step-by-Step", expanded=True):
            for step in st.session_state["bayes_steps"]:
                st.markdown(step)


def _render_total_probability_tab() -> None:
    """Render the Law of Total Probability tab."""
    st.markdown("### Law of Total Probability")
    st.latex(r"P(A) = \sum_{i=1}^{n} P(A|B_i) \times P(B_i)")
    st.markdown(
        """
    If B₁, B₂, ..., Bₙ form a partition of the sample space
    (mutually exclusive and exhaustive), we can calculate P(A)
    by summing over all scenarios.
    """
    )

    # Number of partition events
    n_partitions = st.slider(
        "Number of partition events",
        min_value=2,
        max_value=5,
        value=3,
        key="total_n",
    )

    # Input for each partition
    prior_probs = []
    conditional_probs = []
    labels = []

    cols = st.columns(n_partitions)
    for i in range(n_partitions):
        with cols[i]:
            st.markdown(f"**B{i+1}**")
            label = st.text_input(
                f"Label",
                value=f"B{i+1}",
                key=f"total_label_{i}",
            )
            labels.append(label)
            p_bi = st.slider(
                f"P({label})",
                0.0,
                1.0,
                1.0 / n_partitions,
                key=f"total_p_b_{i}",
            )
            prior_probs.append(p_bi)
            p_a_given_bi = st.slider(
                f"P(A|{label})",
                0.0,
                1.0,
                0.5,
                key=f"total_p_a_given_b_{i}",
            )
            conditional_probs.append(p_a_given_bi)

    # Normalize prior probabilities
    prior_sum = sum(prior_probs)
    if not np.isclose(prior_sum, 1.0, atol=1e-6):
        st.warning(f"Priors sum to {prior_sum:.4f}. They will be normalized.")
        prior_probs = [p / prior_sum for p in prior_probs]

    if st.button("Calculate Total Probability", key="total_calc"):
        try:
            result, steps = total_probability(prior_probs, conditional_probs)
            st.session_state["total_result"] = result
            st.session_state["total_steps"] = steps
            st.session_state["total_prior"] = prior_probs
            st.session_state["total_cond"] = conditional_probs
            st.session_state["total_labels"] = labels
        except Exception as e:
            st.error(str(e))

    if "total_result" in st.session_state:
        st.metric("P(A)", f"{st.session_state['total_result']:.4f}")

        # Show tree diagram
        st.markdown("#### Probability Tree Diagram")
        render_tree_diagram(
            st.session_state["total_prior"],
            st.session_state["total_cond"],
            st.session_state["total_labels"],
        )

        with st.expander("Step-by-Step", expanded=True):
            for step in st.session_state["total_steps"]:
                st.markdown(step)


def render_probability_explanation() -> None:
    """
    Render educational content about probability concepts.

    This function provides comprehensive explanations of:
    - Basic probability concepts
    - Conditional probability and independence
    - Bayes' theorem and its applications
    - The Law of Total Probability
    - Real-world applications
    """
    st.markdown("---")
    st.header("Understanding Probability")

    # Introduction
    with st.expander("What is Probability?", expanded=False):
        st.markdown(
            """
        **Probability** is the mathematical study of uncertainty and randomness.
        It quantifies how likely an event is to occur, expressed as a number
        between 0 and 1.

        ### Key Concepts

        - **Sample Space (S)**: The set of all possible outcomes
        - **Event (A)**: A subset of the sample space
        - **Probability P(A)**: A number between 0 and 1 indicating how likely A is

        ### Axioms of Probability

        1. **Non-negativity**: P(A) ≥ 0 for any event A
        2. **Normalization**: P(S) = 1 for the entire sample space
        3. **Additivity**: For mutually exclusive events A and B:
           P(A∪B) = P(A) + P(B)

        ### Interpreting Probability

        - **Frequentist**: Long-run frequency of occurrence
        - **Bayesian**: Degree of belief or confidence
        """
        )

    # Conditional Probability
    with st.expander("Conditional Probability and Independence", expanded=False):
        st.markdown(
            """
        ### Conditional Probability

        **P(A|B)** reads as "the probability of A given B."

        It answers: "If we know B has occurred, what's the probability of A?"

        """
        )
        st.latex(r"P(A|B) = \frac{P(A \cap B)}{P(B)}")

        st.markdown(
            """
        ### Independence

        Two events A and B are **independent** if the occurrence of one
        does not affect the probability of the other.

        Mathematically: P(A∩B) = P(A) × P(B)

        Equivalently: P(A|B) = P(A)

        ### Examples

        **Independent Events:**
        - Flipping a coin twice (first flip doesn't affect second)
        - Drawing cards with replacement

        **Dependent Events:**
        - Drawing cards without replacement
        - Weather and traffic accidents
        """
        )

    # Bayes' Theorem
    with st.expander("Bayes' Theorem", expanded=False):
        st.markdown(
            """
        ### Bayes' Theorem

        Bayes' theorem describes how to update probabilities based on new evidence.

        """
        )
        st.latex(r"P(A|B) = \frac{P(B|A) \times P(A)}{P(B)}")

        st.markdown(
            """
        ### Components

        - **P(A)**: Prior probability (initial belief before evidence)
        - **P(B|A)**: Likelihood (how likely is the evidence if A is true)
        - **P(B)**: Evidence (total probability of observing B)
        - **P(A|B)**: Posterior probability (updated belief after evidence)

        ### Example: Medical Testing

        A test for a disease has 99% accuracy. The disease affects 1% of the population.
        If you test positive, what's the probability you have the disease?

        - P(Disease) = 0.01 (prior)
        - P(Positive|Disease) = 0.99 (sensitivity)
        - P(Positive|No Disease) = 0.01 (false positive rate)
        - P(Positive) = 0.99 × 0.01 + 0.01 × 0.99 = 0.0198

        P(Disease|Positive) = (0.99 × 0.01) / 0.0198 = **0.5 (50%)**

        Even with a 99% accurate test, there's a 50% chance it's a false positive!
        """
        )

    # Total Probability
    with st.expander("Law of Total Probability", expanded=False):
        st.markdown(
            """
        ### Law of Total Probability

        If B₁, B₂, ..., Bₙ form a partition of the sample space
        (mutually exclusive and exhaustive), then:

        """
        )
        st.latex(r"P(A) = \sum_{i=1}^{n} P(A|B_i) \times P(B_i)")

        st.markdown(
            """
        ### When to Use

        Use the Law of Total Probability when:
        - You can't calculate P(A) directly
        - You know conditional probabilities under different scenarios
        - The scenarios partition the sample space

        ### Example: Quality Control

        A factory has 3 machines producing widgets:
        - Machine 1: 50% of production, 2% defect rate
        - Machine 2: 30% of production, 3% defect rate
        - Machine 3: 20% of production, 5% defect rate

        What's the probability a random widget is defective?

        P(Defect) = 0.02 × 0.5 + 0.03 × 0.3 + 0.05 × 0.2
        P(Defect) = 0.01 + 0.009 + 0.01 = **0.029 (2.9%)**
        """
        )

    # Common Mistakes
    with st.expander("Common Mistakes to Avoid", expanded=False):
        st.markdown(
            """
        ### 1. Gambler's Fallacy

        **Mistake:** "I've flipped 5 heads in a row, so tails is due."

        **Reality:** Each flip is independent. P(Tails) = 0.5 regardless of history.

        ### 2. Confusing P(A|B) with P(B|A)

        **Mistake:** "The test is 99% accurate, so P(Disease|Positive) = 0.99"

        **Reality:** P(Positive|Disease) ≠ P(Disease|Positive)
        Use Bayes' theorem to convert between them.

        ### 3. Ignoring Base Rates

        **Mistake:** Focusing only on the test accuracy, ignoring disease prevalence.

        **Reality:** Low base rates lead to many false positives even with accurate tests.

        ### 4. Assuming Independence

        **Mistake:** Treating dependent events as independent.

        **Reality:** Always check if P(A∩B) = P(A) × P(B) before assuming independence.

        ### 5. Probability > 1 or < 0

        **Mistake:** Calculations that give probabilities outside [0, 1].

        **Reality:** Probabilities must always be between 0 and 1. Check your math!
        """
        )

    # Real-World Applications
    with st.expander("Real-World Applications", expanded=False):
        st.markdown(
            """
        ### 1. Medical Diagnosis

        - Interpreting test results using Bayes' theorem
        - Understanding false positives and false negatives
        - Screening program effectiveness

        ### 2. Machine Learning

        - Naive Bayes classifiers
        - Spam filtering
        - Sentiment analysis

        ### 3. Finance and Risk

        - Credit scoring
        - Insurance pricing
        - Portfolio risk assessment

        ### 4. Quality Control

        - Acceptance sampling
        - Defect rate estimation
        - Process capability analysis

        ### 5. Weather Forecasting

        - Probability of precipitation
        - Ensemble forecasting
        - Climate modeling

        ### 6. Games and Gambling

        - Poker odds calculation
        - Lottery probabilities
        - Sports betting
        """
        )


def render_quick_reference() -> None:
    """
    Render a quick reference card for probability formulas.
    """
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Quick Reference")

    st.sidebar.markdown(
        """
    **Basic Probability:**
    ```
    P(A) = n(A)/n(S)
    ```

    **Complement:**
    ```
    P(A') = 1 - P(A)
    ```

    **Intersection (independent):**
    ```
    P(A∩B) = P(A) × P(B)
    ```

    **Union:**
    ```
    P(A∪B) = P(A) + P(B) - P(A∩B)
    ```

    **Conditional:**
    ```
    P(A|B) = P(A∩B)/P(B)
    ```

    **Bayes' Theorem:**
    ```
    P(A|B) = P(B|A)P(A)/P(B)
    ```
    """
    )


def render_probability_page() -> None:
    """
    Render the complete probability page.

    This is the main entry point that combines all UI components
    for the probability module.
    """
    # Calculator section
    render_probability_calculator()

    # Educational content
    render_probability_explanation()

    # Quick reference in sidebar
    render_quick_reference()
