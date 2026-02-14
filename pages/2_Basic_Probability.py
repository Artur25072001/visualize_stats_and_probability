"""
Basic Probability Page - Streamlit Multi-page Application

This is the main page file for the Basic Probability module of the
Probability Theory and Mathematical Statistics Dashboard.

The page follows the "Calculator Pattern" from the architecture:
- Input panel for parameters
- Results panel with step-by-step breakdown
- Visual representation including Venn diagrams and tree diagrams
- Educational content in expandable sections

File naming convention: The "2_" prefix determines the page order in
Streamlit's navigation, and the emoji appears in the sidebar menu.
"""

import streamlit as st
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import UI components
from ui.probability_ui import (
    render_probability_calculator,
    render_probability_explanation,
    render_quick_reference,
    render_venn_diagram,
    render_tree_diagram,
)


def main():
    """
    Main function to render the Basic Probability page.

    Sets up the page configuration and calls the UI component functions
    to create the complete page layout.
    """
    # Page configuration
    # Note: st.set_page_config must be the first Streamlit command
    st.set_page_config(
        page_title="Basic Probability - Probability Dashboard",
        page_icon=":game_die:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Page title and introduction
    st.title("🎲 Basic Probability")
    st.markdown(
        """
    Welcome to the **Basic Probability Calculator**! This module helps you understand
    and calculate probabilities including:
    
    - **Basic Probability**: P(A) = n(A)/n(S)
    - **Set Operations**: Union, intersection, and complement
    - **Conditional Probability**: P(A|B) = P(A∩B)/P(B)
    - **Bayes' Theorem**: Updating beliefs with new evidence
    - **Law of Total Probability**: Combining probabilities across scenarios
    
    Each calculation includes step-by-step explanations and interactive visualizations.
    """
    )

    # Main calculator section
    render_probability_calculator()

    # Interactive Venn Diagram Section
    st.markdown("---")
    st.header("Interactive Venn Diagram")
    st.markdown(
        """
    Explore how probabilities relate in a two-event Venn diagram.
    Adjust the sliders to see how the regions change.
    """
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        venn_p_a = st.slider(
            "P(A)",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.01,
            help="Probability of event A",
            key="venn_p_a_main",
        )
        venn_p_b = st.slider(
            "P(B)",
            min_value=0.0,
            max_value=1.0,
            value=0.4,
            step=0.01,
            help="Probability of event B",
            key="venn_p_b_main",
        )
        max_intersection = min(venn_p_a, venn_p_b)
        venn_p_int = st.slider(
            "P(A∩B)",
            min_value=0.0,
            max_value=max_intersection,
            value=min(0.2, max_intersection),
            step=0.01,
            help="Probability of both A and B occurring",
            key="venn_p_int_main",
        )

    with col2:
        render_venn_diagram(venn_p_a, venn_p_b, venn_p_int)

    # Educational content section
    render_probability_explanation()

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
