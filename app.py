"""
Main Streamlit Application Entry Point

This is the home page of the Probability Theory and Mathematical Statistics Dashboard.
The application uses Streamlit's native multi-page navigation for organizing content.

Navigation:
- Home (this page)
- Combinatorics
- Basic Probability (future)
- Discrete Random Variables (future)
- Mathematical Statistics (future)
- Hypothesis Testing (future)
"""

import streamlit as st


def main():
    """
    Main function to render the home page.

    Displays an overview of the dashboard and navigation instructions.
    """
    # Page configuration
    st.set_page_config(
        page_title="Probability Theory Dashboard",
        page_icon=":chart_with_upwards_trend:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Title and introduction
    st.title("Probability Theory & Mathematical Statistics Dashboard")
    st.markdown(
        """
    Welcome to the **Interactive Educational Dashboard** for learning probability theory
    and mathematical statistics through visualization and hands-on exploration.
    """
    )

    # Feature overview
    st.markdown("## Available Modules")

    # Create cards for each module
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
        ### :bar_chart: Combinatorics
        Calculate permutations, combinations, and variations with step-by-step explanations.
        
        **Topics covered:**
        - Factorials
        - Permutations (ordered arrangements)
        - Combinations (unordered selections)
        - Variations with/without repetition
        
        *Status: Available*
        """
        )
        if st.button("Open Combinatorics", key="btn_comb"):
            st.info("Use the sidebar navigation to access the Combinatorics page.")

    with col2:
        st.markdown(
            """
        ### :game_die: Basic Probability
        Explore fundamental probability concepts.
        
        **Topics covered:**
        - Event probability
        - Conditional probability
        - Bayes' theorem
        - Independence
        
        *Status: Coming soon*
        """
        )

    with col3:
        st.markdown(
            """
        ### :chart_with_upwards_trend: Discrete Variables
        Study discrete random variables and distributions.
        
        **Topics covered:**
        - PMF and CDF
        - Expected value
        - Variance
        - Common distributions
        
        *Status: Coming soon*
        """
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown(
            """
        ### :bar_chart: Math Statistics
        Learn statistical estimation methods.
        
        **Topics covered:**
        - Sample statistics
        - Method of moments
        - Maximum likelihood estimation
        
        *Status: Coming soon*
        """
        )

    with col5:
        st.markdown(
            """
        ### :test_tube: Hypothesis Testing
        Perform and understand statistical tests.
        
        **Topics covered:**
        - P-values
        - Type I/II errors
        - Chi-squared tests
        - Confidence intervals
        
        *Status: Coming soon*
        """
        )

    with col6:
        st.markdown(
            """
        ### :book: Learning Resources
        Additional educational content.
        
        **Features:**
        - Formula reference sheets
        - Example problems
        - Common mistakes to avoid
        
        *Integrated into each module*
        """
        )

    # Getting started section
    st.markdown("---")
    st.markdown("## Getting Started")
    st.markdown(
        """
    1. **Navigate** using the sidebar menu on the left
    2. **Select a module** to explore (currently Combinatorics is available)
    3. **Enter parameters** and click Calculate to see results
    4. **Read the step-by-step breakdown** to understand the math
    5. **Explore the educational content** in the expandable sections
    
    Each module includes:
    - Interactive calculators with input validation
    - Step-by-step calculation breakdowns
    - Visual representations of concepts
    - Educational explanations and examples
    """
    )

    # Design principles
    with st.expander("About This Dashboard"):
        st.markdown(
            """
        ### Design Principles
        
        - **Separation of Concerns**: Math logic is isolated from UI components
        - **Modularity**: Each topic has its own dedicated module
        - **Reusability**: Common UI components are shared
        - **Educational Focus**: Step-by-step explanations accompany all calculations
        
        ### Technology Stack
        
        - **Streamlit**: Web framework for rapid development
        - **NumPy**: Efficient numerical operations
        - **Plotly**: Interactive visualizations
        - **SciPy**: Statistical functions (future modules)
        
        ### Source Code
        
        The dashboard follows a clean architecture pattern with:
        - `core/` - Pure mathematical functions
        - `ui/` - Streamlit UI components
        - `pages/` - Multi-page application pages
        """
        )


if __name__ == "__main__":
    main()
