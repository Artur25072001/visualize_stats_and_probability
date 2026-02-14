"""
UI components and visualization modules for the Probability Theory Dashboard.

This package contains Streamlit UI components and Plotly visualization
functions for creating interactive educational content.

Modules:
    combinatorics_ui: UI components for combinatorics calculator
    components: Reusable Streamlit components (future)
    plots: Plotly visualization functions (future)
    layouts: Page layout templates (future)
    explanations: Educational text and formulas (future)
"""

from .combinatorics_ui import (
    render_combinatorics_calculator,
    render_combinatorics_explanation,
    render_quick_reference,
    render_combinatorics_page,
)

__all__ = [
    "render_combinatorics_calculator",
    "render_combinatorics_explanation",
    "render_quick_reference",
    "render_combinatorics_page",
]
