# Architecture Document: Interactive Educational Dashboard for Probability Theory and Mathematical Statistics

## Table of Contents

1. [Overview](#overview)
2. [Project File Structure](#project-file-structure)
3. [Module Breakdown](#module-breakdown)
4. [Data Flow](#data-flow)
5. [UI/UX Structure](#uiux-structure)
6. [Key Functions](#key-functions)
7. [Dependencies](#dependencies)

---

## Overview

This document outlines the architecture for an interactive educational dashboard designed to teach Probability Theory and Mathematical Statistics through visualization and hands-on exploration. The application is built using Python with Streamlit as the web framework, providing an intuitive interface for students and educators.

### Design Principles

- **Separation of Concerns**: Math logic is isolated from UI components
- **Modularity**: Each topic has its own dedicated module
- **Reusability**: Common UI components and visualization functions are shared
- **Educational Focus**: Step-by-step explanations accompany all calculations

---

## Project File Structure

```
visualize_stats_and_probability/
│
├── app.py                          # Main Streamlit application entry point
├── requirements.txt                # Python dependencies
├── config.py                       # Global configuration constants
├── README.md                       # Project documentation
│
├── pages/                          # Streamlit multi-page app structure
│   ├── 1_📊_Combinatorics.py       # Combinatorics page
│   ├── 2_🎲_Basic_Probability.py   # Basic probability page
│   ├── 3_📈_Discrete_Variables.py  # Discrete random variables page
│   ├── 4_📊_Math_Statistics.py     # Mathematical statistics page
│   └── 5_🧪_Hypothesis_Testing.py  # Hypothesis testing page
│
├── core/                           # Core mathematical logic modules
│   ├── __init__.py
│   ├── combinatorics.py            # Permutations, Combinations, Variations
│   ├── probability.py              # Event probability, Total probability law
│   ├── random_variables.py         # PMF, CDF calculations
│   ├── statistics.py               # Mean, Variance, Moments, MLE
│   └── hypothesis_testing.py       # P-values, Type I/II errors, Chi-squared
│
├── ui/                             # UI components and visualization
│   ├── __init__.py
│   ├── components.py               # Reusable Streamlit components
│   ├── plots.py                    # Plotly visualization functions
│   ├── layouts.py                  # Page layout templates
│   └── explanations.py             # Educational text and formulas
│
├── utils/                          # Utility functions
│   ├── __init__.py
│   ├── validators.py               # Input validation functions
│   ├── formatters.py               # Data formatting utilities
│   └── constants.py                # Mathematical constants
│
└── assets/                         # Static assets
    └── styles.css                  # Custom CSS for Streamlit
```

---

## Module Breakdown

### Core Modules - Mathematical Logic

#### [`core/combinatorics.py`](core/combinatorics.py)

**Responsibility**: Pure mathematical calculations for combinatorics operations.

| Function            | Purpose                                      |
| ------------------- | -------------------------------------------- |
| `factorial`         | Calculate factorial with memoization         |
| `permutation`       | Calculate P(n,r) = n!/(n-r)!                 |
| `combination`       | Calculate C(n,r) = n!/(r!(n-r)!)             |
| `variation`         | Calculate variations with/without repetition |
| `permutation_steps` | Return step-by-step calculation breakdown    |
| `combination_steps` | Return step-by-step calculation breakdown    |

#### [`core/probability.py`](core/probability.py)

**Responsibility**: Probability calculations and event operations.

| Function                  | Purpose                                |
| ------------------------- | -------------------------------------- | ---------------- |
| `event_probability`       | Calculate basic P(A) = favorable/total |
| `conditional_probability` | Calculate P(A                          | B) = P(A∩B)/P(B) |
| `bayes_theorem`           | Apply Bayes theorem calculations       |
| `total_probability`       | Law of total probability computation   |
| `independence_check`      | Check if events are independent        |
| `venn_regions`            | Calculate all regions for Venn diagram |

#### [`core/random_variables.py`](core/random_variables.py)

**Responsibility**: Discrete random variable operations.

| Function              | Purpose                            |
| --------------------- | ---------------------------------- |
| `calculate_pmf`       | Compute PMF for given distribution |
| `calculate_cdf`       | Compute CDF from PMF               |
| `expected_value`      | Calculate E[X]                     |
| `variance_discrete`   | Calculate Var(X)                   |
| `standard_deviation`  | Calculate σ from variance          |
| `moment_generating`   | Calculate k-th moment              |
| `distribution_params` | Get distribution parameters        |

#### [`core/statistics.py`](core/statistics.py)

**Responsibility**: Statistical calculations and estimations.

| Function              | Purpose                         |
| --------------------- | ------------------------------- |
| `sample_mean`         | Calculate sample mean           |
| `sample_variance`     | Calculate sample variance (n-1) |
| `population_variance` | Calculate population variance   |
| `central_moment`      | Calculate k-th central moment   |
| `method_of_moments`   | Estimate parameters via MoM     |
| `mle_normal`          | MLE for normal distribution     |
| `mle_poisson`         | MLE for Poisson distribution    |
| `mle_binomial`        | MLE for binomial distribution   |

#### [`core/hypothesis_testing.py`](core/hypothesis_testing.py)

**Responsibility**: Hypothesis testing calculations.

| Function                      | Purpose                                |
| ----------------------------- | -------------------------------------- |
| `calculate_p_value`           | Compute p-value for test statistic     |
| `type_i_error`                | Calculate probability of Type I error  |
| `type_ii_error`               | Calculate probability of Type II error |
| `power_test`                  | Calculate statistical power            |
| `chi_squared_goodness_of_fit` | Chi-squared test implementation        |
| `critical_value`              | Get critical value from distribution   |
| `confidence_interval`         | Calculate confidence intervals         |

---

### UI Modules - Visualization and Components

#### [`ui/plots.py`](ui/plots.py)

**Responsibility**: Plotly visualization generation.

| Function                        | Purpose                                       |
| ------------------------------- | --------------------------------------------- |
| `plot_pmf_bar`                  | Bar chart for PMF visualization               |
| `plot_cdf_step`                 | Step plot for CDF visualization               |
| `plot_venn_diagram`             | Interactive Venn diagram                      |
| `plot_tree_diagram`             | Probability tree visualization                |
| `plot_distribution_curve`       | Continuous distribution curves                |
| `plot_hypothesis_regions`       | Visualization of acceptance/rejection regions |
| `plot_chi_squared_distribution` | Chi-squared distribution with critical region |
| `plot_comparison`               | Side-by-side comparison charts                |

#### [`ui/components.py`](ui/components.py)

**Responsibility**: Reusable Streamlit UI components.

| Function               | Purpose                              |
| ---------------------- | ------------------------------------ |
| `parameter_slider`     | Styled slider with bounds validation |
| `data_input_area`      | Text area for dataset input          |
| `result_display`       | Formatted result output box          |
| `formula_display`      | LaTeX formula rendering              |
| `step_by_step_display` | Sequential calculation display       |
| `info_expander`        | Collapsible information panel        |
| `download_results`     | Download button for results          |

#### [`ui/layouts.py`](ui/layouts.py)

**Responsibility**: Page layout templates.

| Function               | Purpose                               |
| ---------------------- | ------------------------------------- |
| `two_column_layout`    | Standard two-column page layout       |
| `three_column_layout`  | Three-column layout for comparisons   |
| `calculator_layout`    | Input-output calculator template      |
| `explorer_layout`      | Interactive exploration template      |
| `theory_practice_tabs` | Tabbed layout for theory and practice |

#### [`ui/explanations.py`](ui/explanations.py)

**Responsibility**: Educational content and explanations.

| Function                      | Purpose                            |
| ----------------------------- | ---------------------------------- |
| `get_topic_introduction`      | Introduction text for each topic   |
| `get_formula_explanation`     | Detailed formula breakdowns        |
| `get_example_walkthrough`     | Step-by-step example explanations  |
| `get_common_mistakes`         | Common misconceptions and pitfalls |
| `get_real_world_applications` | Practical application examples     |

---

### Utility Modules

#### [`utils/validators.py`](utils/validators.py)

**Responsibility**: Input validation and error handling.

| Function                    | Purpose                                  |
| --------------------------- | ---------------------------------------- |
| `validate_positive_integer` | Ensure input is positive integer         |
| `validate_probability`      | Ensure value is between 0 and 1          |
| `validate_dataset`          | Validate numerical dataset format        |
| `validate_parameters`       | Check distribution parameter constraints |
| `sanitize_input`            | Clean and format user input              |

#### [`utils/formatters.py`](utils/formatters.py)

**Responsibility**: Data formatting utilities.

| Function            | Purpose                              |
| ------------------- | ------------------------------------ |
| `format_number`     | Format with appropriate precision    |
| `format_percentage` | Convert to percentage string         |
| `format_scientific` | Scientific notation for small values |
| `format_steps`      | Format calculation steps for display |

---

## Data Flow

### Overall Application Flow

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Page]
    B --> C[Input Validation]
    C -->|Valid| D[Core Math Module]
    C -->|Invalid| E[Error Display]
    D --> F[Calculation Results]
    F --> G[UI Plot Module]
    F --> H[Step-by-step Generator]
    G --> I[Plotly Visualization]
    H --> J[Formatted Explanation]
    I --> K[Streamlit Display]
    J --> K
```

### Component Interaction Flow

```mermaid
flowchart LR
    subgraph UI Layer
        P[Pages]
        C[Components]
        V[Plots]
    end

    subgraph Core Layer
        M[Math Modules]
        E[Explanations]
    end

    subgraph Utils Layer
        VAL[Validators]
        FMT[Formatters]
    end

    P --> C
    P --> V
    C --> VAL
    C --> M
    V --> M
    M --> FMT
    M --> E
```

### Page-Specific Data Flow

#### Combinatorics Page Flow

```mermaid
flowchart TD
    subgraph User Input
        N[Value n]
        R[Value r]
        OP[Operation Type]
    end

    subgraph Core Processing
        VAL[Validate n >= r >= 0]
        CALC[Calculate Result]
        STEPS[Generate Steps]
    end

    subgraph Output
        RES[Numerical Result]
        VIS[Visual Logic Diagram]
        EXP[Formula Explanation]
    end

    N --> VAL
    R --> VAL
    OP --> CALC
    VAL --> CALC
    CALC --> RES
    CALC --> STEPS
    STEPS --> VIS
    STEPS --> EXP
```

#### Hypothesis Testing Page Flow

```mermaid
flowchart TD
    subgraph Input
        DATA[Sample Data]
        H0[Null Hypothesis]
        ALPHA[Significance Level]
        DIST[Distribution Type]
    end

    subgraph Processing
        STAT[Test Statistic]
        PVAL[P-Value Calculation]
        DEC[Decision Logic]
        ERR[Error Analysis]
    end

    subgraph Visualization
        DISTPLOT[Distribution Plot]
        CRIT[Critical Regions]
        RESULT[Result Display]
    end

    DATA --> STAT
    H0 --> STAT
    STAT --> PVAL
    ALPHA --> DEC
    PVAL --> DEC
    DEC --> ERR
    DIST --> DISTPLOT
    ALPHA --> CRIT
    DISTPLOT --> CRIT
    DEC --> RESULT
    ERR --> RESULT
```

---

## UI/UX Structure

### Navigation Structure

Streamlit's native multi-page navigation is used with descriptive page names:

```
📊 Dashboard Home
├── 📊 Combinatorics
├── 🎲 Basic Probability
├── 📈 Discrete Random Variables
├── 📊 Mathematical Statistics
└── 🧪 Hypothesis Testing
```

### Layout Patterns

#### 1. Calculator Pattern

Used for: Combinatorics, Basic Probability

```
┌─────────────────────────────────────────────────────────────┐
│  [Topic Title]                                              │
│  [Brief Description]                                        │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────────────┐  │
│  │   INPUT PANEL       │  │   RESULTS PANEL             │  │
│  │   - Parameter 1     │  │   - Calculated Result       │  │
│  │   - Parameter 2     │  │   - Formula Used            │  │
│  │   - Operation Type  │  │   - Step-by-step            │  │
│  │   [Calculate]       │  │   - Interpretation          │  │
│  └─────────────────────┘  └─────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  [Visualization Area - Diagrams/Charts]                     │
├─────────────────────────────────────────────────────────────┤
│  [Educational Content - Expandable Sections]                │
│  ▶ Theory Explanation                                       │
│  ▶ Example Problems                                         │
│  ▶ Common Mistakes                                          │
└─────────────────────────────────────────────────────────────┘
```

#### 2. Explorer Pattern

Used for: Discrete Random Variables, Mathematical Statistics

```
┌─────────────────────────────────────────────────────────────┐
│  [Topic Title]                                              │
├─────────────────────────────────────────────────────────────┤
│  ┌───────────────────────────────────────────────────────┐  │
│  │   CONTROL PANEL (Sidebar or Top)                      │  │
│  │   [Slider 1] [Slider 2] [Dropdown] [Data Input]       │  │
│  └───────────────────────────────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────────────┐  │
│  │   PMF VISUALIZATION │  │   CDF VISUALIZATION         │  │
│  │   [Interactive]     │  │   [Interactive]             │  │
│  └─────────────────────┘  └─────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  ┌───────────────────────────────────────────────────────┐  │
│  │   STATISTICS SUMMARY                                  │  │
│  │   Mean: X | Variance: Y | Std Dev: Z                  │  │
│  └───────────────────────────────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  [Formula Derivations - Expandable]                         │
└─────────────────────────────────────────────────────────────┘
```

#### 3. Testing Pattern

Used for: Hypothesis Testing

```
┌─────────────────────────────────────────────────────────────┐
│  [Topic Title]                                              │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────────────┐  │
│  │   HYPOTHESIS SETUP  │  │   DISTRIBUTION VISUAL       │  │
│  │   - H0 Input        │  │   [Interactive Plot with    │  │
│  │   - H1 Input        │  │    critical regions]        │  │
│  │   - Alpha Level     │  │                             │  │
│  │   - Test Type       │  │                             │  │
│  └─────────────────────┘  └─────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────────────┐  │
│  │   DATA INPUT        │  │   RESULTS                   │  │
│  │   - Upload CSV      │  │   - Test Statistic          │  │
│  │   - Manual Entry    │  │   - P-Value                 │  │
│  │   - Sample Stats    │  │   - Decision                │  │
│  └─────────────────────┘  │   - Error Analysis          │  │
│                           └─────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  [Interpretation Guide]                                     │
└─────────────────────────────────────────────────────────────┘
```

### Interactive Elements

| Element       | Purpose                     | Implementation                |
| ------------- | --------------------------- | ----------------------------- |
| Sliders       | Parameter adjustment        | `st.slider()` with bounds     |
| Dropdowns     | Distribution/type selection | `st.selectbox()`              |
| Number Inputs | Precise values              | `st.number_input()`           |
| Text Areas    | Dataset entry               | `st.text_area()` with parsing |
| File Uploader | CSV data import             | `st.file_uploader()`          |
| Expanders     | Optional content            | `st.expander()`               |
| Tabs          | Multiple views              | `st.tabs()`                   |

### Color Scheme and Styling

```
Primary:    #1f77b4 (Blue - Charts)
Secondary:  #ff7f0e (Orange - Highlights)
Success:    #2ca02c (Green - Accept regions)
Danger:     #d62728 (Red - Reject regions)
Neutral:    #7f7f7f (Gray - Backgrounds)
```

---

## Key Functions

### Combinatorics Module Functions

```python
# core/combinatorics.py

def factorial(n: int) -> int:
    """
    Calculate factorial with memoization for efficiency.

    Args:
        n: Non-negative integer

    Returns:
        n! as integer

    Raises:
        ValueError: If n is negative
    """
    pass

def permutation(n: int, r: int) -> int:
    """
    Calculate permutations P(n,r) = n!/(n-r)!

    Args:
        n: Total number of items
        r: Number of items to arrange

    Returns:
        Number of possible permutations
    """
    pass

def combination(n: int, r: int) -> int:
    """
    Calculate combinations C(n,r) = n!/(r!(n-r)!)

    Args:
        n: Total number of items
        r: Number of items to select

    Returns:
        Number of possible combinations
    """
    pass

def permutation_steps(n: int, r: int) -> list[dict]:
    """
    Generate step-by-step breakdown of permutation calculation.

    Returns:
        List of steps with formula, substitution, and result
    """
    pass
```

### Probability Module Functions

```python
# core/probability.py

def event_probability(favorable: int, total: int) -> float:
    """
    Calculate basic probability P(A) = favorable/total.
    """
    pass

def total_probability(probabilities: list[float],
                      conditionals: list[float]) -> float:
    """
    Apply law of total probability.
    P(A) = Σ P(A|Bi) * P(Bi)

    Args:
        probabilities: List of P(Bi)
        conditionals: List of P(A|Bi)

    Returns:
        Total probability P(A)
    """
    pass

def venn_regions(p_a: float, p_b: float, p_ab: float) -> dict:
    """
    Calculate all regions for a two-set Venn diagram.

    Returns:
        Dictionary with keys: only_a, only_b, intersection, neither
    """
    pass
```

### Random Variables Module Functions

```python
# core/random_variables.py

def calculate_pmf(values: list, probabilities: list) -> dict:
    """
    Validate and return PMF as dictionary.

    Args:
        values: Possible values of random variable
        probabilities: Corresponding probabilities

    Returns:
        Dictionary mapping values to probabilities

    Raises:
        ValueError: If probabilities don't sum to 1
    """
    pass

def calculate_cdf(pmf: dict) -> dict:
    """
    Calculate CDF from PMF.
    F(x) = P(X ≤ x) = Σ P(X = xi) for xi ≤ x
    """
    pass

def expected_value(pmf: dict) -> float:
    """
    Calculate E[X] = Σ x * P(X = x)
    """
    pass

def variance_discrete(pmf: dict, mean: float = None) -> float:
    """
    Calculate Var(X) = E[X²] - (E[X])²
    or Var(X) = Σ (x - μ)² * P(X = x)
    """
    pass
```

### Statistics Module Functions

```python
# core/statistics.py

def sample_mean(data: list[float]) -> float:
    """
    Calculate sample mean: x̄ = Σxi / n
    """
    pass

def sample_variance(data: list[float]) -> float:
    """
    Calculate unbiased sample variance: s² = Σ(xi - x̄)² / (n-1)
    """
    pass

def method_of_moments(data: list[float],
                      distribution: str) -> dict:
    """
    Estimate distribution parameters using method of moments.

    Args:
        data: Sample data
        distribution: Distribution type - normal, exponential, etc.

    Returns:
        Dictionary of estimated parameters
    """
    pass

def mle_normal(data: list[float]) -> tuple[float, float]:
    """
    MLE for normal distribution parameters.
    μ̂ = x̄
    σ̂² = Σ(xi - x̄)² / n

    Returns:
        Tuple of (mean, variance) estimates
    """
    pass
```

### Hypothesis Testing Module Functions

```python
# core/hypothesis_testing.py

def calculate_p_value(test_statistic: float,
                      distribution: str,
                      parameters: dict,
                      test_type: str) -> float:
    """
    Calculate p-value for hypothesis test.

    Args:
        test_statistic: Calculated test statistic
        distribution: normal, t, chi2, f
        parameters: Distribution parameters - df, etc.
        test_type: two-sided, greater, less

    Returns:
        P-value
    """
    pass

def chi_squared_goodness_of_fit(observed: list[int],
                                 expected: list[float]) -> dict:
    """
    Perform chi-squared goodness of fit test.

    Args:
        observed: Observed frequencies
        expected: Expected frequencies under H0

    Returns:
        Dictionary with chi2_stat, p_value, critical_value, decision
    """
    pass

def type_ii_error(alpha: float,
                  true_param: float,
                  null_param: float,
                  distribution: str) -> float:
    """
    Calculate probability of Type II error (failing to reject false H0).

    Returns:
        β = P(Type II error)
    """
    pass
```

### Visualization Functions

```python
# ui/plots.py

def plot_pmf_bar(values: list, probabilities: list,
                 title: str = "PMF") -> go.Figure:
    """
    Create interactive bar chart for PMF visualization.

    Uses Plotly for hover info and zoom capabilities.
    """
    pass

def plot_cdf_step(values: list, cdf_values: list,
                  title: str = "CDF") -> go.Figure:
    """
    Create step plot for CDF visualization.
    """
    pass

def plot_venn_diagram(regions: dict) -> go.Figure:
    """
    Create interactive Venn diagram for probability visualization.

    Args:
        regions: Dictionary with only_a, only_b, intersection, neither
    """
    pass

def plot_hypothesis_regions(distribution: str,
                            critical_value: float,
                            alpha: float) -> go.Figure:
    """
    Plot distribution with shaded rejection regions.
    """
    pass
```

---

## Dependencies

### Required Packages

| Package     | Version  | Purpose                    | Justification                                                                                       |
| ----------- | -------- | -------------------------- | --------------------------------------------------------------------------------------------------- |
| `streamlit` | >=1.28.0 | Web framework              | Primary UI framework with built-in multi-page support, widgets, and layout components               |
| `numpy`     | >=1.24.0 | Numerical operations       | Efficient array operations, mathematical functions, random number generation                        |
| `scipy`     | >=1.11.0 | Statistical functions      | Probability distributions, statistical tests, optimization for MLE                                  |
| `plotly`    | >=5.18.0 | Interactive visualizations | Interactive charts with hover, zoom, pan; better for educational exploration than static matplotlib |
| `pandas`    | >=2.0.0  | Data manipulation          | Data import, CSV handling, data structure for datasets                                              |

### Optional Packages

| Package      | Version | Purpose             | Justification                                                |
| ------------ | ------- | ------------------- | ------------------------------------------------------------ |
| `matplotlib` | >=3.7.0 | Static plots backup | Some specialized plots may be easier with matplotlib         |
| `sympy`      | >=1.12  | Symbolic math       | Step-by-step formula derivation with symbolic representation |
| `openpyxl`   | >=3.1.0 | Excel file support  | Allow users to upload Excel datasets                         |

### Dependency Rationale

#### Why Streamlit?

- **Rapid Development**: Minimal code for complex UIs
- **Built-in Widgets**: Sliders, inputs, file uploaders ready to use
- **Multi-page Support**: Native navigation structure
- **LaTeX Support**: Mathematical formulas render natively
- **No Frontend Knowledge Required**: Pure Python implementation

#### Why Plotly over Matplotlib?

- **Interactivity**: Hover tooltips show exact values
- **Zoom/Pan**: Users can explore distributions closely
- **Better for Education**: Dynamic exploration aids understanding
- **Streamlit Integration**: Native `st.plotly_chart()` support

#### Why SciPy?

- **Distribution Functions**: 100+ probability distributions built-in
- **Statistical Tests**: Ready implementations of t-tests, chi-squared, etc.
- **Optimization**: `scipy.optimize` for MLE calculations
- **Accuracy**: Battle-tested numerical implementations

### requirements.txt

```
streamlit>=1.28.0
numpy>=1.24.0
scipy>=1.11.0
plotly>=5.18.0
pandas>=2.0.0
sympy>=1.12
```

---

## Implementation Guidelines

### Code Organization Principles

1. **Pure Functions in Core**: All math functions should be pure (no side effects, deterministic)
2. **Single Responsibility**: Each function does one thing well
3. **Type Hints**: All functions should have type annotations
4. **Docstrings**: Google-style docstrings for all public functions
5. **Error Handling**: Validate inputs early, provide clear error messages

### Example Module Structure

```python
# core/combinatorics.py
"""
Combinatorics calculations module.

This module provides pure mathematical functions for combinatorics
operations including permutations, combinations, and variations.
"""

from typing import Dict, List, Tuple
from functools import lru_cache


@lru_cache(maxsize=128)
def factorial(n: int) -> int:
    """Calculate factorial with memoization."""
    if n < 0:
        raise ValueError("Factorial undefined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def permutation(n: int, r: int) -> int:
    """Calculate P(n,r) = n!/(n-r)!"""
    # Implementation here
    pass
```

### Testing Strategy

Each core module should have corresponding test files:

```
tests/
├── test_combinatorics.py
├── test_probability.py
├── test_random_variables.py
├── test_statistics.py
└── test_hypothesis_testing.py
```

---

## Future Considerations

### Potential Extensions

1. **Continuous Distributions**: Add support for continuous random variables
2. **Bayesian Statistics**: Prior/posterior visualization
3. **Regression Analysis**: Interactive regression exploration
4. **Export Features**: PDF report generation
5. **User Progress**: Track learning progress with session state

### Performance Optimizations

1. **Caching**: Use `@st.cache_data` for expensive calculations
2. **Lazy Loading**: Load heavy visualizations only when needed
3. **Session State**: Minimize redundant calculations

---

## Summary

This architecture provides a clean separation between mathematical logic and user interface components, making the codebase:

- **Maintainable**: Each module has a single, clear responsibility
- **Testable**: Pure functions in core modules are easy to unit test
- **Extensible**: New topics can be added by creating new page and core modules
- **Educational**: Step-by-step explanations and visualizations are first-class citizens

The modular design allows educators to easily modify or extend specific topics without affecting others, while students benefit from a consistent, intuitive interface across all probability and statistics concepts.
