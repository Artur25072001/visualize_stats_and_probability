"""
Combinatorics Page - Streamlit Multi-page Application

This is the main page file for the Combinatorics module of the
Probability Theory and Mathematical Statistics Dashboard.

The page follows the "Calculator Pattern" from the architecture:
- Input panel for parameters
- Results panel with step-by-step breakdown
- Visual representation of combinatorial logic
- Educational content in expandable sections

File naming convention: The "1_" prefix determines the page order in
Streamlit's navigation, and the emoji appears in the sidebar menu.
"""

import streamlit as st
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import UI components
from ui.combinatorics_ui import (
    render_combinatorics_calculator,
    render_combinatorics_explanation,
    render_quick_reference,
)


def main():
    """
    Main function to render the Combinatorics page.

    Sets up the page configuration and calls the UI component functions
    to create the complete page layout.
    """
    # Page configuration
    # Note: st.set_page_config must be the first Streamlit command
    st.set_page_config(
        page_title="Combinatorics - Probability Dashboard",
        page_icon=":bar_chart:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Page title and introduction
    st.title("Combinatorics")
    st.markdown(
        """
    Welcome to the **Combinatorics Calculator**! This module helps you understand
    and calculate permutations, combinations, and variations with step-by-step
    explanations and visual representations.
    """
    )

    # Main calculator section
    render_combinatorics_calculator()

    # Educational content section
    render_combinatorics_explanation()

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
