"""
Random variables calculations module.

This module provides pure mathematical functions for discrete random variable
operations including PMF, CDF, expected value, variance, and moments.
Each function returns both the result and a step-by-step breakdown
for educational purposes.

Uses NumPy for numerical operations to ensure precision.
"""

from typing import Tuple, List, Dict, Optional, Union
import numpy as np
from scipy import stats
import math


def calculate_pmf(
    values: List[Union[int, float]], probabilities: List[float]
) -> Tuple[Dict[Union[int, float], float], List[str]]:
    """
    Validate and return PMF (Probability Mass Function) as dictionary.

    The PMF of a discrete random variable X gives the probability that X
    takes on each possible value: P(X = x) for all x in the sample space.

    Properties of a valid PMF:
    1. P(X = x) ≥ 0 for all x
    2. Σ P(X = x) = 1 (sum of all probabilities equals 1)

    Args:
        values: Possible values of random variable X
        probabilities: Corresponding probabilities P(X = x)

    Returns:
        Tuple containing:
            - Dictionary mapping values to probabilities
            - List of step-by-step calculation strings

    Raises:
        ValueError: If lengths don't match, probabilities don't sum to 1,
                   or any probability is negative
        TypeError: If inputs are not proper types

    Examples:
        >>> calculate_pmf([0, 1, 2], [0.25, 0.5, 0.25])
        ({0: 0.25, 1: 0.5, 2: 0.25}, ['PMF Validation:', ...])
    """
    # Input validation
    if not isinstance(values, (list, np.ndarray)):
        raise TypeError(f"values must be a list, got {type(values).__name__}")
    if not isinstance(probabilities, (list, np.ndarray)):
        raise TypeError(
            f"probabilities must be a list, got {type(probabilities).__name__}"
        )
    if len(values) != len(probabilities):
        raise ValueError(
            f"Length mismatch: {len(values)} values vs {len(probabilities)} probabilities"
        )
    if len(values) == 0:
        raise ValueError("Cannot create PMF from empty lists")

    steps = []
    steps.append("**Probability Mass Function (PMF) Validation**")
    steps.append("")
    steps.append("A valid PMF must satisfy:")
    steps.append("  1. P(X = x) ≥ 0 for all x")
    steps.append("  2. Σ P(X = x) = 1")
    steps.append("")
    steps.append(f"Given values: {values}")
    steps.append(f"Given probabilities: {probabilities}")
    steps.append("")

    # Check non-negativity
    steps.append("**Step 1: Check non-negativity**")
    for i, (val, prob) in enumerate(zip(values, probabilities)):
        if prob < 0:
            raise ValueError(f"Probability at index {i} is negative: {prob}")
        steps.append(f"  P(X = {val}) = {prob} ≥ 0 ✓")
    steps.append("All probabilities are non-negative. ✓")
    steps.append("")

    # Check sum equals 1
    steps.append("**Step 2: Check sum equals 1**")
    total_prob = sum(probabilities)
    steps.append(f"  Σ P(X = x) = {' + '.join(str(p) for p in probabilities)}")
    steps.append(f"  Σ P(X = x) = {total_prob:.10f}")

    # Allow small floating point tolerance
    if not np.isclose(total_prob, 1.0, atol=1e-9):
        raise ValueError(
            f"Probabilities sum to {total_prob}, not 1. A valid PMF must sum to 1."
        )
    steps.append("  Sum ≈ 1 ✓")
    steps.append("")

    # Create PMF dictionary
    pmf = {
        float(v) if isinstance(v, (int, np.integer)) else v: float(p)
        for v, p in zip(values, probabilities)
    }

    steps.append("**Result:** Valid PMF created:")
    for val, prob in pmf.items():
        steps.append(f"  P(X = {val}) = {prob:.6f}")

    return pmf, steps


def calculate_cdf(
    pmf: Dict[Union[int, float], float],
) -> Tuple[Dict[Union[int, float], float], List[str]]:
    """
    Calculate CDF (Cumulative Distribution Function) from PMF.

    The CDF F(x) gives the probability that X takes a value less than or
    equal to x: F(x) = P(X ≤ x) = Σ P(X = xi) for all xi ≤ x

    Properties of CDF:
    1. F(x) is non-decreasing
    2. lim(x→-∞) F(x) = 0
    3. lim(x→+∞) F(x) = 1
    4. F(x) is right-continuous

    Args:
        pmf: Dictionary mapping values to probabilities

    Returns:
        Tuple containing:
            - Dictionary mapping values to cumulative probabilities
            - List of step-by-step calculation strings

    Examples:
        >>> calculate_cdf({0: 0.25, 1: 0.5, 2: 0.25})
        ({0: 0.25, 1: 0.75, 2: 1.0}, ['CDF Calculation:', ...])
    """
    if not isinstance(pmf, dict):
        raise TypeError(f"pmf must be a dictionary, got {type(pmf).__name__}")
    if len(pmf) == 0:
        raise ValueError("Cannot calculate CDF from empty PMF")

    steps = []
    steps.append("**Cumulative Distribution Function (CDF) Calculation**")
    steps.append("")
    steps.append("Formula: F(x) = P(X ≤ x) = Σ P(X = xi) for all xi ≤ x")
    steps.append("")
    steps.append(f"Given PMF: {pmf}")
    steps.append("")

    # Sort values in ascending order
    sorted_values = sorted(pmf.keys())

    steps.append("**Step-by-step calculation:**")
    steps.append("")

    cdf = {}
    cumulative = 0.0

    for val in sorted_values:
        prob = pmf[val]
        cumulative += prob
        cdf[val] = cumulative

        # Show calculation
        prev_cumulative = cumulative - prob
        steps.append(f"F({val}) = P(X ≤ {val})")
        steps.append(f"     = P(X = {val}) + previous cumulative")
        steps.append(f"     = {prob} + {prev_cumulative:.6f}")
        steps.append(f"     = {cumulative:.6f}")
        steps.append("")

    steps.append("**Result:** CDF values:")
    for val in sorted_values:
        steps.append(f"  F({val}) = {cdf[val]:.6f}")

    return cdf, steps


def expected_value(pmf: Dict[Union[int, float], float]) -> Tuple[float, List[str]]:
    """
    Calculate expected value E[X] of a discrete random variable.

    The expected value (mean) is the weighted average of all possible values,
    weighted by their probabilities.

    Formula: E[X] = Σ x · P(X = x)

    Properties:
    - E[X] represents the "center" of the distribution
    - E[aX + b] = a·E[X] + b (linearity)
    - E[X + Y] = E[X] + E[Y]

    Args:
        pmf: Dictionary mapping values to probabilities

    Returns:
        Tuple containing:
            - The expected value E[X] as a float
            - List of step-by-step calculation strings

    Examples:
        >>> expected_value({0: 0.25, 1: 0.5, 2: 0.25})
        (1.0, ['Expected Value Calculation:', ...])
    """
    if not isinstance(pmf, dict):
        raise TypeError(f"pmf must be a dictionary, got {type(pmf).__name__}")
    if len(pmf) == 0:
        raise ValueError("Cannot calculate expected value from empty PMF")

    steps = []
    steps.append("**Expected Value (Mean) Calculation**")
    steps.append("")
    steps.append("Formula: E[X] = μ = Σ x · P(X = x)")
    steps.append("")
    steps.append("The expected value represents the long-run average")
    steps.append("of the random variable over many repetitions.")
    steps.append("")
    steps.append(f"Given PMF: {pmf}")
    steps.append("")

    steps.append("**Calculation:**")
    steps.append("")

    # Calculate each term
    terms = []
    total = 0.0

    for val, prob in pmf.items():
        term = val * prob
        terms.append((val, prob, term))
        total += term
        steps.append(f"  {val} × {prob:.6f} = {term:.6f}")

    steps.append("")
    steps.append(f"E[X] = {' + '.join(f'{t[2]:.6f}' for t in terms)}")
    steps.append(f"E[X] = {total:.6f}")
    steps.append("")

    steps.append(f"**Result:** E[X] = μ = {total:.6f}")

    return total, steps


def variance_discrete(
    pmf: Dict[Union[int, float], float], mean: Optional[float] = None
) -> Tuple[float, List[str]]:
    """
    Calculate variance Var(X) of a discrete random variable.

    The variance measures the spread of the distribution around the mean.
    It's the average squared deviation from the mean.

    Formula: Var(X) = σ² = E[(X - μ)²] = E[X²] - (E[X])²

    Properties:
    - Var(X) ≥ 0
    - Var(aX + b) = a² · Var(X)
    - Var(X) = 0 if and only if X is constant

    Args:
        pmf: Dictionary mapping values to probabilities
        mean: Pre-calculated mean (optional, will be calculated if not provided)

    Returns:
        Tuple containing:
            - The variance Var(X) as a float
            - List of step-by-step calculation strings

    Examples:
        >>> variance_discrete({0: 0.25, 1: 0.5, 2: 0.25})
        (0.5, ['Variance Calculation:', ...])
    """
    if not isinstance(pmf, dict):
        raise TypeError(f"pmf must be a dictionary, got {type(pmf).__name__}")
    if len(pmf) == 0:
        raise ValueError("Cannot calculate variance from empty PMF")

    steps = []
    steps.append("**Variance Calculation**")
    steps.append("")
    steps.append("Formula: Var(X) = σ² = E[(X - μ)²] = E[X²] - (E[X])²")
    steps.append("")
    steps.append("The variance measures how spread out the distribution is")
    steps.append("from its mean value.")
    steps.append("")

    # Calculate mean if not provided
    if mean is None:
        mean, mean_steps = expected_value(pmf)
        steps.append("**Step 1: Calculate mean E[X]**")
        for step in mean_steps:
            if step and not step.startswith("**Expected"):
                steps.append(f"  {step}")
        steps.append("")
    else:
        steps.append(f"**Given mean:** μ = E[X] = {mean:.6f}")
        steps.append("")

    steps.append(f"**Step 2: Calculate E[X²]**")
    steps.append("")

    # Calculate E[X²]
    e_x_squared = 0.0
    for val, prob in pmf.items():
        term = (val**2) * prob
        e_x_squared += term
        steps.append(
            f"  ({val})² × {prob:.6f} = {val**2:.6f} × {prob:.6f} = {term:.6f}"
        )

    steps.append("")
    steps.append(f"E[X²] = {e_x_squared:.6f}")
    steps.append("")

    # Calculate variance using computational formula
    steps.append("**Step 3: Apply formula Var(X) = E[X²] - (E[X])²**")
    steps.append("")
    steps.append(f"Var(X) = E[X²] - (E[X])²")
    steps.append(f"Var(X) = {e_x_squared:.6f} - ({mean:.6f})²")
    steps.append(f"Var(X) = {e_x_squared:.6f} - {mean**2:.6f}")

    variance = e_x_squared - (mean**2)

    steps.append(f"Var(X) = {variance:.6f}")
    steps.append("")

    # Alternative calculation using definition
    steps.append("**Alternative: Direct calculation E[(X - μ)²]**")
    steps.append("")
    sum_squared_dev = 0.0
    for val, prob in pmf.items():
        deviation = val - mean
        squared_dev = deviation**2
        term = squared_dev * prob
        sum_squared_dev += term
        steps.append(
            f"  ({val} - {mean:.4f})² × {prob:.6f} = {squared_dev:.6f} × {prob:.6f} = {term:.6f}"
        )

    steps.append(f"  Sum = {sum_squared_dev:.6f}")
    steps.append("")

    steps.append(f"**Result:** Var(X) = σ² = {variance:.6f}")

    return variance, steps


def standard_deviation(
    pmf: Dict[Union[int, float], float],
    mean: Optional[float] = None,
    variance: Optional[float] = None,
) -> Tuple[float, List[str]]:
    """
    Calculate standard deviation σ from variance.

    The standard deviation is the square root of variance and measures
    the typical distance of values from the mean in the original units.

    Formula: σ = √Var(X)

    Args:
        pmf: Dictionary mapping values to probabilities
        mean: Pre-calculated mean (optional)
        variance: Pre-calculated variance (optional)

    Returns:
        Tuple containing:
            - The standard deviation σ as a float
            - List of step-by-step calculation strings

    Examples:
        >>> standard_deviation({0: 0.25, 1: 0.5, 2: 0.25})
        (0.7071..., ['Standard Deviation Calculation:', ...])
    """
    steps = []
    steps.append("**Standard Deviation Calculation**")
    steps.append("")
    steps.append("Formula: σ = √Var(X)")
    steps.append("")

    # Calculate variance if not provided
    if variance is None:
        variance, var_steps = variance_discrete(pmf, mean)
        steps.append("**Step 1: Calculate variance**")
        for step in var_steps:
            if step and not step.startswith("**Variance"):
                steps.append(f"  {step}")
        steps.append("")
    else:
        steps.append(f"**Given variance:** Var(X) = σ² = {variance:.6f}")
        steps.append("")

    std_dev = np.sqrt(variance)

    steps.append(f"σ = √{variance:.6f}")
    steps.append(f"σ = {std_dev:.6f}")
    steps.append("")

    steps.append(f"**Result:** Standard Deviation σ = {std_dev:.6f}")
    steps.append("")
    steps.append(
        f"**Interpretation:** On average, values deviate from the mean by about {std_dev:.4f} units."
    )

    return std_dev, steps


def moment_generating(
    pmf: Dict[Union[int, float], float], k: int
) -> Tuple[float, List[str]]:
    """
    Calculate the k-th moment E[X^k] of a discrete random variable.

    The k-th moment is the expected value of X raised to the k-th power.
    It characterizes the shape of the distribution.

    Formula: E[X^k] = Σ x^k · P(X = x)

    Special moments:
    - k=1: First moment = Mean (E[X])
    - k=2: Second moment E[X²] (used in variance calculation)
    - k=3: Third moment (related to skewness)
    - k=4: Fourth moment (related to kurtosis)

    Args:
        pmf: Dictionary mapping values to probabilities
        k: Order of the moment (positive integer)

    Returns:
        Tuple containing:
            - The k-th moment as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If k is not a positive integer

    Examples:
        >>> moment_generating({0: 0.25, 1: 0.5, 2: 0.25}, 2)
        (1.5, ['Second Moment Calculation:', ...])
    """
    if not isinstance(k, (int, np.integer)) or k < 1:
        raise ValueError(f"k must be a positive integer, got {k}")

    steps = []
    steps.append(f"**{k}-th Moment Calculation**")
    steps.append("")
    steps.append(f"Formula: E[X^{k}] = Σ x^{k} · P(X = x)")
    steps.append("")

    # Special case descriptions
    if k == 1:
        steps.append("Note: The 1st moment is the mean E[X].")
    elif k == 2:
        steps.append("Note: The 2nd moment E[X²] is used to calculate variance.")
    elif k == 3:
        steps.append("Note: The 3rd moment is related to skewness (asymmetry).")
    elif k == 4:
        steps.append("Note: The 4th moment is related to kurtosis (tail heaviness).")
    steps.append("")

    steps.append(f"Given PMF: {pmf}")
    steps.append("")

    steps.append("**Calculation:**")
    steps.append("")

    moment = 0.0
    terms = []

    for val, prob in pmf.items():
        x_to_k = val**k
        term = x_to_k * prob
        terms.append((val, x_to_k, prob, term))
        moment += term
        steps.append(
            f"  ({val})^{k} × {prob:.6f} = {x_to_k:.6f} × {prob:.6f} = {term:.6f}"
        )

    steps.append("")
    steps.append(f"E[X^{k}] = {' + '.join(f'{t[3]:.6f}' for t in terms)}")
    steps.append(f"E[X^{k}] = {moment:.6f}")
    steps.append("")

    steps.append(f"**Result:** E[X^{k}] = {moment:.6f}")

    return moment, steps


def central_moment(
    pmf: Dict[Union[int, float], float], k: int, mean: Optional[float] = None
) -> Tuple[float, List[str]]:
    """
    Calculate the k-th central moment E[(X - μ)^k].

    Central moments measure the shape of the distribution relative to the mean.

    Formula: μ_k = E[(X - μ)^k] = Σ (x - μ)^k · P(X = x)

    Special central moments:
    - k=1: Always 0 (E[X - μ] = 0)
    - k=2: Variance
    - k=3: Related to skewness
    - k=4: Related to kurtosis

    Args:
        pmf: Dictionary mapping values to probabilities
        k: Order of the central moment (positive integer)
        mean: Pre-calculated mean (optional)

    Returns:
        Tuple containing:
            - The k-th central moment as a float
            - List of step-by-step calculation strings

    Examples:
        >>> central_moment({0: 0.25, 1: 0.5, 2: 0.25}, 2)
        (0.5, ['Second Central Moment (Variance):', ...])
    """
    if not isinstance(k, (int, np.integer)) or k < 1:
        raise ValueError(f"k must be a positive integer, got {k}")

    steps = []
    steps.append(f"**{k}-th Central Moment Calculation**")
    steps.append("")
    steps.append(f"Formula: μ_{k} = E[(X - μ)^{k}] = Σ (x - μ)^{k} · P(X = x)")
    steps.append("")

    # Special case descriptions
    if k == 1:
        steps.append("Note: The 1st central moment is always 0.")
    elif k == 2:
        steps.append("Note: The 2nd central moment is the variance.")
    elif k == 3:
        steps.append("Note: The 3rd central moment is related to skewness.")
    elif k == 4:
        steps.append("Note: The 4th central moment is related to kurtosis.")
    steps.append("")

    # Calculate mean if not provided
    if mean is None:
        mean, mean_steps = expected_value(pmf)
        steps.append("**Step 1: Calculate mean**")
        steps.append(f"  μ = E[X] = {mean:.6f}")
        steps.append("")

    steps.append(f"**Step 2: Calculate E[(X - μ)^{k}]**")
    steps.append("")

    moment = 0.0
    for val, prob in pmf.items():
        deviation = val - mean
        dev_to_k = deviation**k
        term = dev_to_k * prob
        moment += term
        steps.append(
            f"  ({val} - {mean:.4f})^{k} × {prob:.6f} = {dev_to_k:.6f} × {prob:.6f} = {term:.6f}"
        )

    steps.append("")
    steps.append(f"μ_{k} = {moment:.6f}")
    steps.append("")

    steps.append(f"**Result:** {k}-th Central Moment = {moment:.6f}")

    return moment, steps


# ============================================================================
# Standard Discrete Distributions
# ============================================================================


def binomial_pmf(n: int, p: float) -> Tuple[Dict[int, float], List[str]]:
    """
    Generate PMF for Binomial distribution B(n, p).

    The binomial distribution models the number of successes in n
    independent Bernoulli trials, each with success probability p.

    Formula: P(X = k) = C(n,k) · p^k · (1-p)^(n-k)

    Parameters:
    - n: Number of trials
    - p: Probability of success on each trial

    Mean: E[X] = n·p
    Variance: Var(X) = n·p·(1-p)

    Args:
        n: Number of trials (positive integer)
        p: Success probability (between 0 and 1)

    Returns:
        Tuple containing:
            - Dictionary mapping k to P(X = k)
            - List of step-by-step calculation strings

    Raises:
        ValueError: If n is not positive or p not in [0, 1]
    """
    if not isinstance(n, (int, np.integer)) or n < 0:
        raise ValueError(f"n must be a non-negative integer, got {n}")
    if not isinstance(p, (int, float)) or not 0 <= p <= 1:
        raise ValueError(f"p must be between 0 and 1, got {p}")

    steps = []
    steps.append("**Binomial Distribution PMF**")
    steps.append("")
    steps.append("Formula: P(X = k) = C(n,k) · p^k · (1-p)^(n-k)")
    steps.append("")
    steps.append(f"Parameters: n = {n}, p = {p}")
    steps.append("")

    pmf = {}
    q = 1 - p

    steps.append("**Calculating PMF values:**")
    steps.append("")

    for k in range(n + 1):
        # Use scipy for accurate calculation
        prob = stats.binom.pmf(k, n, p)
        pmf[k] = float(prob)

        # Show calculation steps
        from math import comb

        c_nk = comb(n, k)
        steps.append(f"P(X = {k}) = C({n},{k}) · {p}^{k} · {q}^{n-k}")
        steps.append(f"       = {c_nk} · {p**k:.6f} · {q**(n-k):.6f}")
        steps.append(f"       = {prob:.6f}")
        steps.append("")

    # Distribution properties
    mean = n * p
    variance = n * p * q
    steps.append(f"**Distribution Properties:**")
    steps.append(f"  Mean: E[X] = n·p = {n}·{p} = {mean:.4f}")
    steps.append(f"  Variance: Var(X) = n·p·(1-p) = {n}·{p}·{q} = {variance:.4f}")

    return pmf, steps


def poisson_pmf(lambd: float, max_k: int = 20) -> Tuple[Dict[int, float], List[str]]:
    """
    Generate PMF for Poisson distribution Pois(λ).

    The Poisson distribution models the number of events occurring in
    a fixed interval, given a constant average rate λ.

    Formula: P(X = k) = (λ^k · e^(-λ)) / k!

    Parameters:
    - λ (lambda): Average rate (positive number)

    Mean: E[X] = λ
    Variance: Var(X) = λ

    Args:
        lambd: Average rate (positive number)
        max_k: Maximum k value to calculate (default 20)

    Returns:
        Tuple containing:
            - Dictionary mapping k to P(X = k)
            - List of step-by-step calculation strings

    Raises:
        ValueError: If lambd is not positive
    """
    if not isinstance(lambd, (int, float)) or lambd < 0:
        raise ValueError(f"λ must be a non-negative number, got {lambd}")

    steps = []
    steps.append("**Poisson Distribution PMF**")
    steps.append("")
    steps.append("Formula: P(X = k) = (λ^k · e^(-λ)) / k!")
    steps.append("")
    steps.append(f"Parameter: λ = {lambd}")
    steps.append("")

    pmf = {}

    steps.append("**Calculating PMF values:**")
    steps.append("")

    for k in range(max_k + 1):
        prob = stats.poisson.pmf(k, lambd)
        pmf[k] = float(prob)

        if k <= 5 or prob > 0.001:  # Show detailed steps for significant values
            steps.append(f"P(X = {k}) = ({lambd}^{k} · e^(-{lambd})) / {k}!")
            steps.append(
                f"       = ({lambd**k:.6f} · {np.exp(-lambd):.6f}) / {math.factorial(k)}"
            )
            steps.append(f"       = {prob:.6f}")
            steps.append("")

    # Distribution properties
    steps.append(f"**Distribution Properties:**")
    steps.append(f"  Mean: E[X] = λ = {lambd}")
    steps.append(f"  Variance: Var(X) = λ = {lambd}")

    return pmf, steps


def geometric_pmf(p: float, max_k: int = 20) -> Tuple[Dict[int, float], List[str]]:
    """
    Generate PMF for Geometric distribution Geom(p).

    The geometric distribution models the number of trials needed to
    get the first success in repeated Bernoulli trials.

    Formula: P(X = k) = (1-p)^(k-1) · p

    Parameters:
    - p: Probability of success on each trial

    Mean: E[X] = 1/p
    Variance: Var(X) = (1-p)/p²

    Args:
        p: Success probability (between 0 and 1, exclusive)
        max_k: Maximum k value to calculate (default 20)

    Returns:
        Tuple containing:
            - Dictionary mapping k to P(X = k)
            - List of step-by-step calculation strings

    Raises:
        ValueError: If p is not in (0, 1]
    """
    if not isinstance(p, (int, float)) or not 0 < p <= 1:
        raise ValueError(f"p must be in (0, 1], got {p}")

    steps = []
    steps.append("**Geometric Distribution PMF**")
    steps.append("")
    steps.append("Formula: P(X = k) = (1-p)^(k-1) · p")
    steps.append("")
    steps.append(f"Parameter: p = {p}")
    steps.append("")
    steps.append("X represents the number of trials until the first success.")
    steps.append("")

    pmf = {}
    q = 1 - p

    steps.append("**Calculating PMF values:**")
    steps.append("")

    for k in range(1, max_k + 1):
        prob = stats.geom.pmf(k, p)
        pmf[k] = float(prob)

        if k <= 5 or prob > 0.01:
            steps.append(f"P(X = {k}) = (1-{p})^({k}-1) · {p}")
            steps.append(f"       = {q}^{k-1} · {p}")
            steps.append(f"       = {q**(k-1):.6f} · {p}")
            steps.append(f"       = {prob:.6f}")
            steps.append("")

    # Distribution properties
    mean = 1 / p
    variance = q / (p**2)
    steps.append(f"**Distribution Properties:**")
    steps.append(f"  Mean: E[X] = 1/p = 1/{p} = {mean:.4f}")
    steps.append(f"  Variance: Var(X) = (1-p)/p² = {q}/{p**2:.4f} = {variance:.4f}")

    return pmf, steps


def uniform_discrete_pmf(a: int, b: int) -> Tuple[Dict[int, float], List[str]]:
    """
    Generate PMF for discrete uniform distribution U(a, b).

    The discrete uniform distribution assigns equal probability to each
    integer value from a to b inclusive.

    Formula: P(X = k) = 1/(b - a + 1) for k = a, a+1, ..., b

    Mean: E[X] = (a + b) / 2
    Variance: Var(X) = ((b - a + 1)² - 1) / 12

    Args:
        a: Lower bound (integer)
        b: Upper bound (integer, must be >= a)

    Returns:
        Tuple containing:
            - Dictionary mapping k to P(X = k)
            - List of step-by-step calculation strings

    Raises:
        ValueError: If a > b
    """
    if not isinstance(a, (int, np.integer)):
        raise ValueError(f"a must be an integer, got {type(a).__name__}")
    if not isinstance(b, (int, np.integer)):
        raise ValueError(f"b must be an integer, got {type(b).__name__}")
    if a > b:
        raise ValueError(f"a ({a}) must be <= b ({b})")

    steps = []
    steps.append("**Discrete Uniform Distribution PMF**")
    steps.append("")
    steps.append("Formula: P(X = k) = 1/(b - a + 1) for k = a, a+1, ..., b")
    steps.append("")
    steps.append(f"Parameters: a = {a}, b = {b}")
    steps.append("")

    n = b - a + 1
    prob = 1 / n

    steps.append(f"Number of values: n = b - a + 1 = {b} - {a} + 1 = {n}")
    steps.append(f"Probability of each value: P(X = k) = 1/{n} = {prob:.6f}")
    steps.append("")

    pmf = {}
    for k in range(a, b + 1):
        pmf[k] = prob

    steps.append("**PMF:**")
    for k in range(a, b + 1):
        steps.append(f"  P(X = {k}) = {prob:.6f}")
    steps.append("")

    # Distribution properties
    mean = (a + b) / 2
    variance = ((b - a + 1) ** 2 - 1) / 12
    steps.append(f"**Distribution Properties:**")
    steps.append(f"  Mean: E[X] = (a + b)/2 = ({a} + {b})/2 = {mean:.4f}")
    steps.append(
        f"  Variance: Var(X) = ((b-a+1)² - 1)/12 = ({n}² - 1)/12 = {variance:.4f}"
    )

    return pmf, steps


def hypergeometric_pmf(N: int, K: int, n: int) -> Tuple[Dict[int, float], List[str]]:
    """
    Generate PMF for Hypergeometric distribution.

    The hypergeometric distribution models the number of successes in n
    draws without replacement from a population of N items with K successes.

    Formula: P(X = k) = C(K,k) · C(N-K, n-k) / C(N, n)

    Parameters:
    - N: Population size
    - K: Number of successes in population
    - n: Number of draws

    Mean: E[X] = n·K/N
    Variance: Var(X) = n·K·(N-K)·(N-n) / (N²·(N-1))

    Args:
        N: Population size (positive integer)
        K: Number of successes in population (0 <= K <= N)
        n: Number of draws (0 <= n <= N)

    Returns:
        Tuple containing:
            - Dictionary mapping k to P(X = k)
            - List of step-by-step calculation strings

    Raises:
        ValueError: If parameters are invalid
    """
    # Input validation
    if not all(isinstance(x, (int, np.integer)) for x in [N, K, n]):
        raise ValueError("N, K, and n must be integers")
    if N < 1:
        raise ValueError(f"N must be positive, got {N}")
    if not 0 <= K <= N:
        raise ValueError(f"K must be in [0, N], got K={K}, N={N}")
    if not 0 <= n <= N:
        raise ValueError(f"n must be in [0, N], got n={n}, N={N}")

    steps = []
    steps.append("**Hypergeometric Distribution PMF**")
    steps.append("")
    steps.append("Formula: P(X = k) = C(K,k) · C(N-K, n-k) / C(N, n)")
    steps.append("")
    steps.append(f"Parameters:")
    steps.append(f"  N = {N} (population size)")
    steps.append(f"  K = {K} (successes in population)")
    steps.append(f"  n = {n} (number of draws)")
    steps.append("")

    pmf = {}

    # Range of possible k values
    k_min = max(0, n - (N - K))
    k_max = min(K, n)

    steps.append(f"Possible values of X: k ∈ [{k_min}, {k_max}]")
    steps.append("")
    steps.append("**Calculating PMF values:**")
    steps.append("")

    for k in range(k_min, k_max + 1):
        prob = stats.hypergeom.pmf(k, N, K, n)
        pmf[k] = float(prob)

        steps.append(f"P(X = {k}) = C({K},{k}) · C({N-K},{n-k}) / C({N},{n})")
        steps.append(f"       = {prob:.6f}")
        steps.append("")

    # Distribution properties
    mean = n * K / N
    if N > 1:
        variance = n * K * (N - K) * (N - n) / (N**2 * (N - 1))
    else:
        variance = 0
    steps.append(f"**Distribution Properties:**")
    steps.append(f"  Mean: E[X] = n·K/N = {n}·{K}/{N} = {mean:.4f}")
    steps.append(f"  Variance: Var(X) = {variance:.4f}")

    return pmf, steps


def negative_binomial_pmf(
    r: int, p: float, max_k: int = 30
) -> Tuple[Dict[int, float], List[str]]:
    """
    Generate PMF for Negative Binomial distribution.

    The negative binomial distribution models the number of failures
    before the r-th success in repeated Bernoulli trials.

    Formula: P(X = k) = C(k + r - 1, k) · p^r · (1-p)^k

    Parameters:
    - r: Number of successes needed
    - p: Probability of success on each trial

    Mean: E[X] = r·(1-p)/p
    Variance: Var(X) = r·(1-p)/p²

    Args:
        r: Number of successes (positive integer)
        p: Success probability (between 0 and 1)
        max_k: Maximum k value to calculate (default 30)

    Returns:
        Tuple containing:
            - Dictionary mapping k to P(X = k)
            - List of step-by-step calculation strings

    Raises:
        ValueError: If parameters are invalid
    """
    if not isinstance(r, (int, np.integer)) or r < 1:
        raise ValueError(f"r must be a positive integer, got {r}")
    if not isinstance(p, (int, float)) or not 0 < p <= 1:
        raise ValueError(f"p must be in (0, 1], got {p}")

    steps = []
    steps.append("**Negative Binomial Distribution PMF**")
    steps.append("")
    steps.append("Formula: P(X = k) = C(k + r - 1, k) · p^r · (1-p)^k")
    steps.append("")
    steps.append(f"Parameters:")
    steps.append(f"  r = {r} (number of successes needed)")
    steps.append(f"  p = {p} (success probability)")
    steps.append("")
    steps.append("X represents the number of failures before the r-th success.")
    steps.append("")

    pmf = {}
    q = 1 - p

    steps.append("**Calculating PMF values:**")
    steps.append("")

    for k in range(max_k + 1):
        prob = stats.nbinom.pmf(k, r, p)
        pmf[k] = float(prob)

        if k <= 5 or prob > 0.01:
            from math import comb

            c_val = comb(k + r - 1, k)
            steps.append(f"P(X = {k}) = C({k}+{r}-1, {k}) · {p}^{r} · {q}^{k}")
            steps.append(f"       = C({k+r-1}, {k}) · {p**r:.6f} · {q**k:.6f}")
            steps.append(f"       = {c_val} · {p**r:.6f} · {q**k:.6f}")
            steps.append(f"       = {prob:.6f}")
            steps.append("")

    # Distribution properties
    mean = r * q / p
    variance = r * q / (p**2)
    steps.append(f"**Distribution Properties:**")
    steps.append(f"  Mean: E[X] = r·(1-p)/p = {r}·{q}/{p} = {mean:.4f}")
    steps.append(
        f"  Variance: Var(X) = r·(1-p)/p² = {r}·{q}/{p**2:.4f} = {variance:.4f}"
    )

    return pmf, steps


def distribution_summary(
    pmf: Dict[Union[int, float], float],
) -> Tuple[Dict[str, float], List[str]]:
    """
    Calculate a comprehensive summary of distribution statistics.

    This function computes all major statistics for a discrete distribution:
    - Mean (Expected Value)
    - Variance
    - Standard Deviation
    - Skewness
    - Kurtosis
    - Mode
    - Median

    Args:
        pmf: Dictionary mapping values to probabilities

    Returns:
        Tuple containing:
            - Dictionary of statistics
            - List of step-by-step calculation strings
    """
    steps = []
    steps.append("**Distribution Summary Statistics**")
    steps.append("")

    # Calculate basic statistics
    mean, _ = expected_value(pmf)
    variance, _ = variance_discrete(pmf, mean)
    std_dev, _ = standard_deviation(pmf, mean, variance)

    # Calculate skewness and kurtosis using central moments
    m3, _ = central_moment(pmf, 3, mean)
    m4, _ = central_moment(pmf, 4, mean)

    # Skewness: γ1 = E[(X-μ)³] / σ³
    if std_dev > 0:
        skewness = m3 / (std_dev**3)
    else:
        skewness = 0

    # Kurtosis: γ2 = E[(X-μ)⁴] / σ⁴ - 3 (excess kurtosis)
    if variance > 0:
        kurtosis = m4 / (variance**2) - 3
    else:
        kurtosis = 0

    # Mode: value with highest probability
    mode = max(pmf, key=pmf.get)
    mode_prob = pmf[mode]

    # Median: smallest value x where F(x) >= 0.5
    cdf, _ = calculate_cdf(pmf)
    median = None
    for val in sorted(cdf.keys()):
        if cdf[val] >= 0.5:
            median = val
            break

    summary = {
        "mean": mean,
        "variance": variance,
        "std_dev": std_dev,
        "skewness": skewness,
        "kurtosis": kurtosis,
        "mode": mode,
        "median": median,
    }

    steps.append(f"**Mean (Expected Value):** {mean:.6f}")
    steps.append(f"**Variance:** {variance:.6f}")
    steps.append(f"**Standard Deviation:** {std_dev:.6f}")
    steps.append(f"**Skewness:** {skewness:.6f}")
    steps.append(f"  (Negative = left-skewed, Positive = right-skewed)")
    steps.append(f"**Excess Kurtosis:** {kurtosis:.6f}")
    steps.append(f"  (>0 = heavy tails, <0 = light tails)")
    steps.append(f"**Mode:** {mode} (P = {mode_prob:.6f})")
    steps.append(f"**Median:** {median}")

    return summary, steps
