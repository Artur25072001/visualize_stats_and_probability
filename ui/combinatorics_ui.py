"""
Combinatorics UI components module.

This module provides Streamlit UI components for the combinatorics calculator,
including input forms, result displays, and educational visualizations.

Uses Plotly for interactive visualizations that help students understand
combinatorial concepts through visual representation.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from typing import Tuple, List, Optional
import numpy as np

# Import core mathematical functions
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.combinatorics import (
    factorial,
    permutation,
    combination,
    variation,
    get_combinatorics_visualization_data,
)


def render_combinatorics_calculator() -> None:
    """
    Render the main combinatorics calculator UI component.

    This function creates an interactive calculator with:
    - Dropdown to select calculation type (Permutation, Combination, Variation)
    - Number inputs for n and r parameters
    - Checkbox for "with repetition" (for variations)
    - Display area for results and step-by-step breakdown
    - Visual representation of the selection process

    The calculator follows the "Calculator Pattern" from the architecture,
    with input panel on the left and results panel on the right.
    """
    st.subheader("Combinatorics Calculator")
    st.markdown(
        """
    Calculate permutations, combinations, and variations with step-by-step explanations.
    """
    )

    # Create two-column layout
    col_input, col_results = st.columns([1, 2])

    with col_input:
        st.markdown("### Input Parameters")

        # Operation type selector
        operation_type = st.selectbox(
            "Select Calculation Type",
            options=[
                "Permutation (P)",
                "Combination (C)",
                "Variation without Repetition (V)",
                "Variation with Repetition (V')",
            ],
            help=(
                "**Permutation**: Ordered arrangements where order matters\n\n"
                "**Combination**: Unordered selections where order doesn't matter\n\n"
                "**Variation without Repetition**: Like permutation, each item used once\n\n"
                "**Variation with Repetition**: Items can be repeated (like PIN codes)"
            ),
        )

        # Parameter inputs
        n = st.number_input(
            "n (Total items)",
            min_value=0,
            max_value=100,
            value=5,
            step=1,
            help="The total number of distinct items to choose from",
        )

        r = st.number_input(
            "r (Items to select/arrange)",
            min_value=0,
            max_value=100,
            value=3,
            step=1,
            help="The number of items to select or arrange",
        )

        # Calculate button
        calculate_clicked = st.button("Calculate", type="primary")

    with col_results:
        st.markdown("### Results")

        if calculate_clicked:
            # Perform calculation based on selected operation
            try:
                result, steps = _perform_calculation(operation_type, n, r)

                # Display the result prominently
                st.markdown(f"### Result: **{result:,}**")

                # Display step-by-step breakdown
                with st.expander("Step-by-Step Calculation", expanded=True):
                    for step in steps:
                        if step.startswith("**") and step.endswith("**"):
                            # Bold header
                            st.markdown(step)
                        elif step == "":
                            st.markdown("")
                        else:
                            # Regular step
                            st.markdown(step)

                # Display formula
                _display_formula(operation_type, n, r)

                # Display visualization
                st.markdown("### Visual Representation")
                _render_selection_visualization(n, r, operation_type, result)

            except ValueError as e:
                st.error(f"**Error:** {str(e)}")
                st.markdown(
                    """
                **Common issues:**
                - Ensure n and r are non-negative integers
                - For permutations and variations without repetition, r cannot exceed n
                """
                )
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")
        else:
            st.info("Enter parameters and click 'Calculate' to see results.")

    # Show comparison table
    if calculate_clicked and "result" in dir():
        try:
            _render_comparison_table(n, r)
        except:
            pass  # Comparison table is optional


def _perform_calculation(operation_type: str, n: int, r: int) -> Tuple[int, List[str]]:
    """
    Perform the selected combinatorics calculation.

    Args:
        operation_type: The selected operation from the dropdown
        n: Total number of items
        r: Number of items to select/arrange

    Returns:
        Tuple of (result, steps)
    """
    if operation_type == "Permutation (P)":
        return permutation(n, r)
    elif operation_type == "Combination (C)":
        return combination(n, r)
    elif operation_type == "Variation without Repetition (V)":
        return variation(n, r, with_repetition=False)
    elif operation_type == "Variation with Repetition (V')":
        return variation(n, r, with_repetition=True)
    else:
        raise ValueError(f"Unknown operation type: {operation_type}")


def _display_formula(operation_type: str, n: int, r: int) -> None:
    """
    Display the mathematical formula for the selected operation.

    Uses Streamlit's LaTeX support to render mathematical formulas
    in a clean, educational format.
    """
    with st.expander("Formula Reference"):
        if operation_type == "Permutation (P)":
            st.markdown("**Permutation Formula:**")
            st.latex(r"P(n,r) = \frac{n!}{(n-r)!}")
            st.markdown(f"Applied: $P({n},{r}) = \\frac{{{n}!}}{{({n}-{r})!}}$")

        elif operation_type == "Combination (C)":
            st.markdown("**Combination Formula:**")
            st.latex(r"C(n,r) = \frac{n!}{r!(n-r)!}")
            st.markdown(
                f"Applied: $C({n},{r}) = \\frac{{{n}!}}{{{r}! \\times ({n}-{r})!}}$"
            )

        elif operation_type == "Variation without Repetition (V)":
            st.markdown("**Variation without Repetition Formula:**")
            st.latex(r"V(n,r) = \frac{n!}{(n-r)!} = P(n,r)")
            st.markdown(
                "Same as permutation - ordered arrangements without repetition."
            )

        elif operation_type == "Variation with Repetition (V')":
            st.markdown("**Variation with Repetition Formula:**")
            st.latex(r"V'(n,r) = n^r")
            st.markdown(f"Applied: $V'({n},{r}) = {n}^{r}$")


def _render_selection_visualization(
    n: int, r: int, operation_type: str, result: int
) -> None:
    """
    Create a Plotly visualization showing the selection process.

    This visualization helps students understand combinatorial concepts
    by showing:
    - The pool of items (n items)
    - The selection process (r items selected)
    - Whether order matters (permutation vs combination)
    - Whether repetition is allowed

    Args:
        n: Total number of items
        r: Number of items selected
        operation_type: The type of combinatorial operation
        result: The calculated result
    """
    # Limit visualization for very large n
    if n > 20:
        st.info(f"Visualization simplified for n={n} (showing first 20 items)")
        n_viz = 20
    else:
        n_viz = n

    # Create figure with subplots
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("Item Pool", "Selection Process"),
        specs=[[{"type": "scatter"}, {"type": "scatter"}]],
    )

    # Generate item labels
    item_labels = [chr(65 + i) if i < 26 else f"Item{i+1}" for i in range(n_viz)]

    # Left plot: Item pool (all items)
    # Arrange items in a grid
    cols = min(5, n_viz)
    rows_needed = (n_viz + cols - 1) // cols

    pool_x = []
    pool_y = []
    pool_text = []

    for i in range(n_viz):
        col = i % cols
        row = i // cols
        pool_x.append(col)
        pool_y.append(-row)  # Negative to flip y-axis
        pool_text.append(item_labels[i])

    # Add all items to pool
    fig.add_trace(
        go.Scatter(
            x=pool_x,
            y=pool_y,
            mode="markers+text",
            marker=dict(size=40, color="#1f77b4", line=dict(color="white", width=2)),
            text=pool_text,
            textposition="middle center",
            textfont=dict(size=14, color="white"),
            name="Available Items",
            hovertemplate="%{text}<extra></extra>",
        ),
        row=1,
        col=1,
    )

    # Right plot: Selection visualization
    r_viz = min(r, n_viz)

    # Determine selection style based on operation type
    if "Combination" in operation_type:
        # Combinations: show as a set (unordered)
        sel_x = list(range(r_viz))
        sel_y = [0] * r_viz
        sel_color = "#2ca02c"  # Green
        arrangement_text = "Set (order doesn't matter)"
    elif "Repetition" in operation_type and "with" in operation_type:
        # Variation with repetition: show positions
        sel_x = list(range(r_viz))
        sel_y = [0] * r_viz
        sel_color = "#ff7f0e"  # Orange
        arrangement_text = "Positions (can repeat)"
    else:
        # Permutations/Variations: show as ordered sequence
        sel_x = list(range(r_viz))
        sel_y = [0] * r_viz
        sel_color = "#9467bd"  # Purple
        arrangement_text = "Sequence (order matters)"

    # Add selected items
    selected_labels = item_labels[:r_viz]

    fig.add_trace(
        go.Scatter(
            x=sel_x,
            y=sel_y,
            mode="markers+text",
            marker=dict(size=50, color=sel_color, line=dict(color="white", width=2)),
            text=selected_labels,
            textposition="middle center",
            textfont=dict(size=16, color="white"),
            name=f"Selected ({arrangement_text})",
            hovertemplate="Position %{x:+1}: %{text}<extra></extra>",
        ),
        row=1,
        col=2,
    )

    # Add arrows showing selection (if r <= n_viz)
    if r_viz <= n_viz and r_viz > 0:
        for i in range(r_viz):
            fig.add_annotation(
                x=sel_x[i],
                y=sel_y[i] - 0.8,
                ax=pool_x[i],
                ay=pool_y[i] + 0.3,
                axref="x",
                ayref="y",
                xref="x2",
                yref="y2",
                showarrow=True,
                arrowhead=2,
                arrowsize=1,
                arrowcolor="gray",
                row=1,
                col=2,
            )

    # Update layout
    fig.update_xaxes(
        showgrid=False,
        showticklabels=False,
        zeroline=False,
        range=[-1, max(cols, r_viz)],
    )
    fig.update_yaxes(
        showgrid=False,
        showticklabels=False,
        zeroline=False,
        range=[-rows_needed - 0.5, 1.5],
    )

    # Add title with result
    fig.update_layout(
        height=300,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
        annotations=[
            dict(
                text=f"Total possibilities: {result:,}",
                xref="paper",
                yref="paper",
                x=0.75,
                y=1.1,
                showarrow=False,
                font=dict(size=16, color="#1f77b4"),
            )
        ],
    )

    st.plotly_chart(fig, use_container_width=True)


def _render_comparison_table(n: int, r: int) -> None:
    """
    Render a comparison table showing all combinatorics results.

    This helps students understand the relationships between
    different combinatorial operations.
    """
    st.markdown("### Comparison of All Operations")

    try:
        # Calculate all operations (with error handling for invalid combinations)
        perm_result, _ = permutation(n, r) if r <= n else (0, [])
        combo_result, _ = combination(n, r) if r <= n else (0, [])
        var_result, _ = variation(n, r, False) if r <= n else (0, [])
        var_rep_result, _ = variation(n, r, True)

        # Create comparison data
        comparison_data = {
            "Operation": [
                "Permutation P(n,r)",
                "Combination C(n,r)",
                "Variation V(n,r)",
                "Variation V'(n,r)",
            ],
            "Formula": ["n!/(n-r)!", "n!/(r!(n-r)!)", "n!/(n-r)!", "n^r"],
            "Order Matters": ["Yes", "No", "Yes", "Yes"],
            "Repetition Allowed": ["No", "No", "No", "Yes"],
            f"Result (n={n}, r={r})": [
                f"{perm_result:,}" if r <= n else "N/A (r>n)",
                f"{combo_result:,}" if r <= n else "N/A (r>n)",
                f"{var_result:,}" if r <= n else "N/A (r>n)",
                f"{var_rep_result:,}",
            ],
        }

        st.table(comparison_data)

        # Add insight
        if r <= n:
            st.markdown(
                f"""
            **Key Insight:** 
            - Permutation = {perm_result:,} arrangements (order matters)
            - Combination = {combo_result:,} selections (order doesn't matter)
            - Ratio: P/C = {perm_result // combo_result if combo_result > 0 else 'N/A'} = r! 
              (each combination corresponds to r! permutations)
            """
            )

    except Exception as e:
        st.warning(f"Could not generate comparison table: {str(e)}")


def render_combinatorics_explanation() -> None:
    """
    Render educational content about combinatorics concepts.

    This function provides comprehensive explanations of:
    - What combinatorics is and why it matters
    - The difference between permutations and combinations
    - Real-world applications
    - Common mistakes and how to avoid them

    Content is organized in expandable sections for easy navigation.
    """
    st.markdown("---")
    st.header("Understanding Combinatorics")

    # Introduction
    with st.expander("What is Combinatorics?", expanded=False):
        st.markdown(
            """
        **Combinatorics** is the branch of mathematics dealing with counting, 
        arrangement, and combination of objects. It answers questions like:
        
        - "How many ways can I arrange these books on a shelf?"
        - "How many different teams can I form from a group?"
        - "How many possible passwords are there?"
        
        ### Why is it Important?
        
        Combinatorics is fundamental to:
        - **Probability Theory**: Calculating the number of favorable outcomes
        - **Computer Science**: Algorithm analysis, cryptography
        - **Statistics**: Sample space calculations
        - **Everyday Life**: Lottery odds, password security, scheduling
        
        ### The Three Main Questions
        
        1. **Does order matter?** (Permutation vs Combination)
        2. **Can items repeat?** (With or without repetition)
        3. **How many items are we selecting?** (The value of r)
        """
        )

    # Permutations
    with st.expander("Permutations - When Order Matters", expanded=False):
        st.markdown(
            """
        ### Permutations
        
        A **permutation** is an ordered arrangement of items. The order matters!
        
        **Example:** Arranging 3 people in a line
        - Alice, Bob, Charlie is different from Charlie, Bob, Alice
        - Each arrangement is a different permutation
        
        ### Formula
        
        """
        )
        st.latex(r"P(n,r) = \frac{n!}{(n-r)!}")

        st.markdown(
            """
        ### When to Use Permutations
        
        - Arranging people in a line
        - Creating passwords/PINs (without repeating digits)
        - Assigning distinct roles to people
        - Ranking items (1st, 2nd, 3rd place)
        
        ### Example Problem
        
        **Question:** How many ways can 5 runners finish a race (1st, 2nd, 3rd)?
        
        **Solution:**
        - n = 5 (total runners)
        - r = 3 (positions to fill)
        - P(5,3) = 5!/(5-3)! = 5!/2! = 120/2 = **60 ways**
        """
        )

    # Combinations
    with st.expander("Combinations - When Order Doesn't Matter", expanded=False):
        st.markdown(
            """
        ### Combinations
        
        A **combination** is an unordered selection of items. The order does NOT matter!
        
        **Example:** Choosing 3 people for a team
        - {Alice, Bob, Charlie} is the same as {Charlie, Bob, Alice}
        - They're the same team regardless of how you list them
        
        ### Formula
        
        """
        )
        st.latex(r"C(n,r) = \frac{n!}{r!(n-r)!}")

        st.markdown(
            """
        ### When to Use Combinations
        
        - Forming committees or teams
        - Choosing items from a menu
        - Selecting lottery numbers
        - Dealing cards (the order you receive them doesn't matter)
        
        ### Example Problem
        
        **Question:** How many ways to choose 3 toppings from 8 available toppings?
        
        **Solution:**
        - n = 8 (total toppings)
        - r = 3 (toppings to choose)
        - C(8,3) = 8!/(3! × 5!) = 40320/(6 × 120) = **56 ways**
        
        ### The Relationship: P(n,r) = C(n,r) × r!
        
        Each combination of r items can be arranged in r! different ways.
        That's why permutations are always greater than or equal to combinations.
        """
        )

    # Variations
    with st.expander("Variations - With and Without Repetition", expanded=False):
        st.markdown(
            """
        ### Variations
        
        **Variations** (also called arrangements) generalize permutations by
        allowing for repetition in some cases.
        
        ### Variation Without Repetition
        
        Same as permutation: V(n,r) = P(n,r)
        
        Each item can only be used once.
        
        ### Variation With Repetition
        
        """
        )
        st.latex(r"V'(n,r) = n^r")

        st.markdown(
            """
        Items CAN be repeated!
        
        **Example:** How many 4-digit PINs can be made using digits 0-9?
        - n = 10 (digits 0-9)
        - r = 4 (positions in the PIN)
        - V'(10,4) = 10^4 = **10,000 possible PINs**
        
        ### When to Use Variations With Repetition
        
        - Creating passwords/PINs
        - Rolling dice multiple times
        - Flipping coins multiple times
        - Any situation where the same item can be selected multiple times
        """
        )

    # Common Mistakes
    with st.expander("Common Mistakes to Avoid", expanded=False):
        st.markdown(
            """
        ### 1. Confusing Permutation with Combination
        
        **Mistake:** Using combination when order matters.
        
        **Example:** "How many ways can 3 medals (gold, silver, bronze) be awarded 
        to 8 runners?"
        
        - Wrong: C(8,3) = 56 (treats all outcomes as equal)
        - Right: P(8,3) = 336 (gold to Alice is different from gold to Bob)
        
        ### 2. Forgetting the r! Factor
        
        The relationship P(n,r) = C(n,r) × r! is crucial:
        - If order matters, multiply by r!
        - If order doesn't matter, divide by r!
        
        ### 3. Not Recognizing Repetition
        
        **Example:** "How many 3-letter 'words' can be made from A, B, C?"
        
        - Without repetition: P(3,3) = 6 (ABC, ACB, BAC, BCA, CAB, CBA)
        - With repetition: 3^3 = 27 (includes AAA, BBB, AAB, etc.)
        
        ### 4. Ignoring Constraints
        
        Always check:
        - Is r > n? (Invalid for permutations without repetition)
        - Are there any restrictions? (e.g., "no two adjacent items")
        
        ### 5. Factorial Overflow
        
        For large n, factorials grow extremely fast:
        - 20! = 2.4 × 10^18
        - 100! has 158 digits!
        
        Use logarithms or specialized functions for very large calculations.
        """
        )

    # Real-World Applications
    with st.expander("Real-World Applications", expanded=False):
        st.markdown(
            """
        ### 1. Lottery and Gambling
        
        **Powerball Lottery:**
        - Choose 5 numbers from 69, plus 1 Powerball from 26
        - C(69,5) × 26 = 11,238,513 × 26 = **292,201,338 possible combinations**
        - Odds of winning: 1 in 292 million!
        
        ### 2. Password Security
        
        **8-character password using lowercase letters:**
        - With repetition: 26^8 = **208 billion combinations**
        - This is why longer passwords are more secure!
        
        ### 3. Sports Scheduling
        
        **Round-robin tournament with n teams:**
        - Each pair plays once: C(n,2) games
        - 10 teams = C(10,2) = 45 games
        
        ### 4. Genetics
        
        **DNA sequences:**
        - 4 bases (A, T, G, C) in sequences of length n
        - 4^n possible sequences
        - A gene of length 1000 has 4^1000 possible sequences!
        
        ### 5. Quality Control
        
        **Sampling without replacement:**
        - Inspecting r items from a batch of n
        - Number of possible samples: C(n,r)
        """
        )


def render_quick_reference() -> None:
    """
    Render a quick reference card for combinatorics formulas.

    This provides a compact summary that students can refer to
    while working on problems.
    """
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Quick Reference")

    st.sidebar.markdown(
        """
    **Permutation** (order matters):
    ```
    P(n,r) = n!/(n-r)!
    ```
    
    **Combination** (order doesn't matter):
    ```
    C(n,r) = n!/(r!(n-r)!)
    ```
    
    **Variation with repetition:**
    ```
    V'(n,r) = n^r
    ```
    
    **Key relationship:**
    ```
    P(n,r) = C(n,r) × r!
    ```
    """
    )

    # Quick calculator in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Quick Factorial")
    n_quick = st.sidebar.number_input("n!", min_value=0, max_value=20, value=5)
    if st.sidebar.button("Calculate Factorial"):
        result, steps = factorial(n_quick)
        st.sidebar.success(f"{n_quick}! = {result:,}")


# Main render function for the page
def render_combinatorics_page() -> None:
    """
    Render the complete combinatorics page.

    This is the main entry point that combines all UI components
    for the combinatorics module.
    """
    # Calculator section
    render_combinatorics_calculator()

    # Educational content
    render_combinatorics_explanation()

    # Quick reference in sidebar
    render_quick_reference()
