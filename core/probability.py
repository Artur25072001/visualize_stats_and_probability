"""
Probability calculations module.

This module provides pure mathematical functions for basic probability
operations including event probability, conditional probability, Bayes' theorem,
and the Law of Total Probability. Each function returns both the result and
a step-by-step breakdown for educational purposes.

Uses NumPy for numerical operations to ensure precision and handle edge cases.
"""

from typing import Tuple, List, Union, Optional
import numpy as np


def calculate_probability(
    favorable_outcomes: int, total_outcomes: int
) -> Tuple[float, List[str]]:
    """
    Calculate basic probability P(A) = n(A)/n(S) with step-by-step breakdown.

    The probability of an event A is the ratio of the number of favorable
    outcomes to the total number of possible outcomes in the sample space.

    Formula: P(A) = n(A) / n(S) = favorable_outcomes / total_outcomes

    Args:
        favorable_outcomes: Number of outcomes favorable to event A (non-negative)
        total_outcomes: Total number of possible outcomes (positive integer)

    Returns:
        Tuple containing:
            - The probability P(A) as a float between 0 and 1
            - List of step-by-step calculation strings

    Raises:
        ValueError: If total_outcomes is zero or negative, or if favorable_outcomes
                   exceeds total_outcomes
        TypeError: If inputs are not integers

    Examples:
        >>> calculate_probability(3, 6)
        (0.5, ['P(A) = n(A) / n(S)', 'P(A) = 3 / 6', 'P(A) = 0.5'])

        >>> calculate_probability(1, 2)
        (0.5, ['P(A) = n(A) / n(S)', 'P(A) = 1 / 2', 'P(A) = 0.5'])
    """
    # Input validation
    if not isinstance(favorable_outcomes, (int, np.integer)):
        raise TypeError(
            f"favorable_outcomes must be an integer, got {type(favorable_outcomes).__name__}"
        )
    if not isinstance(total_outcomes, (int, np.integer)):
        raise TypeError(
            f"total_outcomes must be an integer, got {type(total_outcomes).__name__}"
        )
    if total_outcomes <= 0:
        raise ValueError(f"total_outcomes must be positive, got {total_outcomes}")
    if favorable_outcomes < 0:
        raise ValueError(
            f"favorable_outcomes cannot be negative, got {favorable_outcomes}"
        )
    if favorable_outcomes > total_outcomes:
        raise ValueError(
            f"favorable_outcomes ({favorable_outcomes}) cannot exceed total_outcomes ({total_outcomes})"
        )

    steps = []
    steps.append("**Basic Probability Calculation**")
    steps.append("")
    steps.append("Formula: P(A) = n(A) / n(S)")
    steps.append("Where:")
    steps.append("  - n(A) = number of favorable outcomes")
    steps.append("  - n(S) = total number of outcomes in sample space")
    steps.append("")
    steps.append(f"Given:")
    steps.append(f"  - Favorable outcomes n(A) = {favorable_outcomes}")
    steps.append(f"  - Total outcomes n(S) = {total_outcomes}")
    steps.append("")

    # Calculate probability
    result = favorable_outcomes / total_outcomes

    steps.append(f"Calculation:")
    steps.append(f"  P(A) = {favorable_outcomes} / {total_outcomes}")
    steps.append(f"  P(A) = {result:.6f}")
    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A) = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** There is a {percentage:.2f}% chance that event A will occur."
    )

    return result, steps


def complement_probability(p_a: float) -> Tuple[float, List[str]]:
    """
    Calculate complement probability P(A') = 1 - P(A) with step-by-step breakdown.

    The complement of an event A, denoted A', is the event that A does NOT occur.
    The probability of the complement is always 1 minus the probability of A.

    Formula: P(A') = 1 - P(A)

    Args:
        p_a: Probability of event A (between 0 and 1 inclusive)

    Returns:
        Tuple containing:
            - The complement probability P(A') as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If p_a is not between 0 and 1
        TypeError: If p_a is not a number

    Examples:
        >>> complement_probability(0.3)
        (0.7, ['P(A\\') = 1 - P(A)', 'P(A\\') = 1 - 0.3', 'P(A\\') = 0.7'])
    """
    # Input validation
    if not isinstance(p_a, (int, float, np.floating, np.integer)):
        raise TypeError(f"p_a must be a number, got {type(p_a).__name__}")
    if not 0 <= p_a <= 1:
        raise ValueError(f"p_a must be between 0 and 1, got {p_a}")

    steps = []
    steps.append("**Complement Probability Calculation**")
    steps.append("")
    steps.append("Formula: P(A') = 1 - P(A)")
    steps.append("")
    steps.append("The complement A' represents the event that A does NOT occur.")
    steps.append("")
    steps.append(f"Given: P(A) = {p_a}")
    steps.append("")

    # Calculate complement
    result = 1 - p_a

    steps.append(f"Calculation:")
    steps.append(f"  P(A') = 1 - {p_a}")
    steps.append(f"  P(A') = {result:.6f}")
    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A') = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** There is a {percentage:.2f}% chance that event A will NOT occur."
    )

    return result, steps


def intersection_probability(
    p_a: float,
    p_b: float,
    independent: bool = True,
    p_b_given_a: Optional[float] = None,
) -> Tuple[float, List[str]]:
    """
    Calculate intersection probability P(A∩B) for independent or dependent events.

    For independent events:
        P(A∩B) = P(A) × P(B)

    For dependent events:
        P(A∩B) = P(A) × P(B|A)

    Two events are independent if the occurrence of one does not affect
    the probability of the other.

    Args:
        p_a: Probability of event A (between 0 and 1)
        p_b: Probability of event B (between 0 and 1)
        independent: Whether events A and B are independent (default: True)
        p_b_given_a: Conditional probability P(B|A), required if independent=False

    Returns:
        Tuple containing:
            - The intersection probability P(A∩B) as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If probabilities are not between 0 and 1
        ValueError: If independent=False and p_b_given_a is not provided
        TypeError: If inputs are not numbers

    Examples:
        >>> intersection_probability(0.5, 0.5, independent=True)
        (0.25, ['P(A∩B) = P(A) × P(B)', ...])

        >>> intersection_probability(0.5, 0.5, independent=False, p_b_given_a=0.6)
        (0.3, ['P(A∩B) = P(A) × P(B|A)', ...])
    """
    # Input validation
    for name, value in [("p_a", p_a), ("p_b", p_b)]:
        if not isinstance(value, (int, float, np.floating, np.integer)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    if not independent:
        if p_b_given_a is None:
            raise ValueError("p_b_given_a is required when independent=False")
        if not isinstance(p_b_given_a, (int, float, np.floating, np.integer)):
            raise TypeError(
                f"p_b_given_a must be a number, got {type(p_b_given_a).__name__}"
            )
        if not 0 <= p_b_given_a <= 1:
            raise ValueError(f"p_b_given_a must be between 0 and 1, got {p_b_given_a}")

    steps = []
    steps.append("**Intersection Probability Calculation**")
    steps.append("")
    steps.append(f"Given:")
    steps.append(f"  - P(A) = {p_a}")
    steps.append(f"  - P(B) = {p_b}")
    steps.append("")

    if independent:
        steps.append("Events A and B are **independent**.")
        steps.append("")
        steps.append("Formula: P(A∩B) = P(A) × P(B)")
        steps.append("")
        steps.append(
            "For independent events, the occurrence of one does not affect the other."
        )
        steps.append("")

        result = p_a * p_b

        steps.append(f"Calculation:")
        steps.append(f"  P(A∩B) = {p_a} × {p_b}")
        steps.append(f"  P(A∩B) = {result:.6f}")
    else:
        steps.append("Events A and B are **dependent**.")
        steps.append("")
        steps.append("Formula: P(A∩B) = P(A) × P(B|A)")
        steps.append("")
        steps.append(f"Given: P(B|A) = {p_b_given_a}")
        steps.append("")
        steps.append(
            "For dependent events, the occurrence of A affects the probability of B."
        )
        steps.append("")

        result = p_a * p_b_given_a

        steps.append(f"Calculation:")
        steps.append(f"  P(A∩B) = {p_a} × {p_b_given_a}")
        steps.append(f"  P(A∩B) = {result:.6f}")

    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A∩B) = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** There is a {percentage:.2f}% chance that both events A and B occur simultaneously."
    )

    return result, steps


def union_probability(
    p_a: float, p_b: float, p_intersection: float
) -> Tuple[float, List[str]]:
    """
    Calculate union probability P(A∪B) = P(A) + P(B) - P(A∩B) with step-by-step breakdown.

    The union of events A and B, denoted A∪B, is the event that either A or B
    or both occur. We subtract P(A∩B) to avoid double-counting the intersection.

    Formula: P(A∪B) = P(A) + P(B) - P(A∩B)

    This is also known as the Addition Rule of probability.

    Args:
        p_a: Probability of event A (between 0 and 1)
        p_b: Probability of event B (between 0 and 1)
        p_intersection: Probability of A∩B (between 0 and min(p_a, p_b))

    Returns:
        Tuple containing:
            - The union probability P(A∪B) as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If probabilities are not between 0 and 1, or if
                   p_intersection > min(p_a, p_b)
        TypeError: If inputs are not numbers

    Examples:
        >>> union_probability(0.5, 0.5, 0.25)
        (0.75, ['P(A∪B) = P(A) + P(B) - P(A∩B)', ...])
    """
    # Input validation
    for name, value in [("p_a", p_a), ("p_b", p_b), ("p_intersection", p_intersection)]:
        if not isinstance(value, (int, float, np.floating, np.integer)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    # Validate intersection constraint
    max_intersection = min(p_a, p_b)
    if p_intersection > max_intersection:
        raise ValueError(
            f"p_intersection ({p_intersection}) cannot exceed min(p_a, p_b) = {max_intersection}"
        )

    steps = []
    steps.append("**Union Probability Calculation (Addition Rule)**")
    steps.append("")
    steps.append("Formula: P(A∪B) = P(A) + P(B) - P(A∩B)")
    steps.append("")
    steps.append("The union A∪B represents the event that A OR B (or both) occurs.")
    steps.append("We subtract P(A∩B) to avoid double-counting the overlap.")
    steps.append("")
    steps.append(f"Given:")
    steps.append(f"  - P(A) = {p_a}")
    steps.append(f"  - P(B) = {p_b}")
    steps.append(f"  - P(A∩B) = {p_intersection}")
    steps.append("")

    # Calculate union probability
    result = p_a + p_b - p_intersection

    steps.append(f"Calculation:")
    steps.append(f"  P(A∪B) = {p_a} + {p_b} - {p_intersection}")
    steps.append(f"  P(A∪B) = {p_a + p_b:.6f} - {p_intersection}")
    steps.append(f"  P(A∪B) = {result:.6f}")
    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A∪B) = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** There is a {percentage:.2f}% chance that either event A or event B (or both) occurs."
    )

    # Additional insight
    if p_intersection == 0:
        steps.append("")
        steps.append("**Note:** P(A∩B) = 0, so A and B are mutually exclusive events.")
        steps.append("For mutually exclusive events: P(A∪B) = P(A) + P(B)")

    return result, steps


def conditional_probability(p_a_and_b: float, p_b: float) -> Tuple[float, List[str]]:
    """
    Calculate conditional probability P(A|B) = P(A∩B)/P(B) with step-by-step breakdown.

    The conditional probability P(A|B) is the probability of event A occurring
    given that event B has already occurred. It measures how the probability
    of A changes when we know B has occurred.

    Formula: P(A|B) = P(A∩B) / P(B)

    Args:
        p_a_and_b: Probability of A∩B (both A and B occurring)
        p_b: Probability of event B (must be > 0)

    Returns:
        Tuple containing:
            - The conditional probability P(A|B) as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If p_b is zero (division by zero) or if probabilities
                   are not between 0 and 1
        ValueError: If p_a_and_b > p_b (intersection cannot exceed individual probability)
        TypeError: If inputs are not numbers

    Examples:
        >>> conditional_probability(0.3, 0.5)
        (0.6, ['P(A|B) = P(A∩B) / P(B)', 'P(A|B) = 0.3 / 0.5', 'P(A|B) = 0.6'])
    """
    # Input validation
    for name, value in [("p_a_and_b", p_a_and_b), ("p_b", p_b)]:
        if not isinstance(value, (int, float, np.floating, np.integer)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    if p_b == 0:
        raise ValueError("p_b cannot be zero (division by zero)")
    if p_a_and_b > p_b:
        raise ValueError(f"p_a_and_b ({p_a_and_b}) cannot exceed p_b ({p_b})")

    steps = []
    steps.append("**Conditional Probability Calculation**")
    steps.append("")
    steps.append("Formula: P(A|B) = P(A∩B) / P(B)")
    steps.append("")
    steps.append("P(A|B) reads as 'the probability of A given B'.")
    steps.append(
        "It represents the probability of A occurring, given that B has already occurred."
    )
    steps.append("")
    steps.append(f"Given:")
    steps.append(f"  - P(A∩B) = {p_a_and_b}")
    steps.append(f"  - P(B) = {p_b}")
    steps.append("")

    # Calculate conditional probability
    result = p_a_and_b / p_b

    steps.append(f"Calculation:")
    steps.append(f"  P(A|B) = {p_a_and_b} / {p_b}")
    steps.append(f"  P(A|B) = {result:.6f}")
    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A|B) = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** Given that event B has occurred, there is a {percentage:.2f}% chance that event A also occurs."
    )

    # Check for independence
    # If P(A|B) = P(A), then A and B are independent
    steps.append("")
    steps.append("**Note:** If P(A|B) = P(A), then events A and B are independent.")

    return result, steps


def bayes_theorem(
    p_b_given_a: float, p_a: float, p_b: float
) -> Tuple[float, List[str]]:
    """
    Apply Bayes' theorem to calculate P(A|B) from P(B|A), P(A), and P(B).

    Bayes' theorem describes the probability of an event based on prior
    knowledge of conditions related to the event. It's fundamental to
    Bayesian statistics and machine learning.

    Formula: P(A|B) = [P(B|A) × P(A)] / P(B)

    Where:
        - P(A|B) = Posterior probability (what we want to find)
        - P(B|A) = Likelihood (probability of B given A)
        - P(A) = Prior probability of A
        - P(B) = Total probability of B (evidence)

    Args:
        p_b_given_a: Conditional probability P(B|A) (between 0 and 1)
        p_a: Prior probability P(A) (between 0 and 1)
        p_b: Total probability P(B) (between 0 and 1, must be > 0)

    Returns:
        Tuple containing:
            - The posterior probability P(A|B) as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If p_b is zero or if probabilities are not between 0 and 1
        TypeError: If inputs are not numbers

    Examples:
        >>> bayes_theorem(0.8, 0.1, 0.2)
        (0.4, ['P(A|B) = [P(B|A) × P(A)] / P(B)', ...])
    """
    # Input validation
    for name, value in [
        ("p_b_given_a", p_b_given_a),
        ("p_a", p_a),
        ("p_b", p_b),
    ]:
        if not isinstance(value, (int, float, np.floating, np.integer)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    if p_b == 0:
        raise ValueError("p_b cannot be zero (division by zero)")

    steps = []
    steps.append("**Bayes' Theorem Calculation**")
    steps.append("")
    steps.append("Formula: P(A|B) = [P(B|A) × P(A)] / P(B)")
    steps.append("")
    steps.append("Bayes' theorem allows us to 'reverse' conditional probabilities.")
    steps.append("It calculates the probability of A given B, using P(B|A).")
    steps.append("")
    steps.append(f"Given:")
    steps.append(f"  - P(B|A) = {p_b_given_a} (likelihood)")
    steps.append(f"  - P(A) = {p_a} (prior probability)")
    steps.append(f"  - P(B) = {p_b} (evidence)")
    steps.append("")

    # Calculate numerator
    numerator = p_b_given_a * p_a

    steps.append(f"Step 1: Calculate the numerator")
    steps.append(f"  P(B|A) × P(A) = {p_b_given_a} × {p_a}")
    steps.append(f"  P(B|A) × P(A) = {numerator:.6f}")
    steps.append("")

    # Calculate result
    result = numerator / p_b

    steps.append(f"Step 2: Divide by P(B)")
    steps.append(f"  P(A|B) = {numerator:.6f} / {p_b}")
    steps.append(f"  P(A|B) = {result:.6f}")
    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A|B) = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** After observing evidence B, the updated probability of A is {percentage:.2f}%."
    )
    steps.append("")
    steps.append("**Bayesian Interpretation:**")
    steps.append(f"  - Prior belief: P(A) = {p_a:.4f}")
    steps.append(f"  - After evidence B: P(A|B) = {result:.4f}")

    # Show how belief changed
    if result > p_a:
        steps.append(
            f"  - Evidence B **increased** our belief in A by {(result - p_a) * 100:.2f} percentage points."
        )
    elif result < p_a:
        steps.append(
            f"  - Evidence B **decreased** our belief in A by {(p_a - result) * 100:.2f} percentage points."
        )
    else:
        steps.append(f"  - Evidence B did not change our belief in A.")

    return result, steps


def total_probability(
    prior_probs: List[float], conditional_probs: List[float]
) -> Tuple[float, List[str]]:
    """
    Apply the Law of Total Probability to calculate P(A).

    The Law of Total Probability states that if B₁, B₂, ..., Bₙ form a
    partition of the sample space (mutually exclusive and exhaustive),
    then:

    Formula: P(A) = Σ P(A∩Bᵢ) = Σ P(A|Bᵢ) × P(Bᵢ)

    This is useful when we can't calculate P(A) directly but know the
    conditional probabilities under different scenarios.

    Args:
        prior_probs: List of prior probabilities [P(B₁), P(B₂), ...]
                    Must sum to 1 (or very close due to floating point)
        conditional_probs: List of conditional probabilities [P(A|B₁), P(A|B₂), ...]
                          Must have same length as prior_probs

    Returns:
        Tuple containing:
            - The total probability P(A) as a float
            - List of step-by-step calculation strings

    Raises:
        ValueError: If lists have different lengths, are empty, or if
                   probabilities don't satisfy constraints
        TypeError: If inputs are not lists of numbers

    Examples:
        >>> total_probability([0.3, 0.5, 0.2], [0.1, 0.2, 0.3])
        (0.19, ['P(A) = Σ P(A|Bᵢ) × P(Bᵢ)', ...])
    """
    # Input validation
    if not isinstance(prior_probs, list) or not isinstance(conditional_probs, list):
        raise TypeError("prior_probs and conditional_probs must be lists")

    if len(prior_probs) == 0:
        raise ValueError("prior_probs cannot be empty")

    if len(prior_probs) != len(conditional_probs):
        raise ValueError(
            f"prior_probs and conditional_probs must have same length. "
            f"Got {len(prior_probs)} and {len(conditional_probs)}"
        )

    # Validate individual probabilities
    for i, p in enumerate(prior_probs):
        if not isinstance(p, (int, float, np.floating, np.integer)):
            raise TypeError(
                f"prior_probs[{i}] must be a number, got {type(p).__name__}"
            )
        if not 0 <= p <= 1:
            raise ValueError(f"prior_probs[{i}] must be between 0 and 1, got {p}")

    for i, p in enumerate(conditional_probs):
        if not isinstance(p, (int, float, np.floating, np.integer)):
            raise TypeError(
                f"conditional_probs[{i}] must be a number, got {type(p).__name__}"
            )
        if not 0 <= p <= 1:
            raise ValueError(f"conditional_probs[{i}] must be between 0 and 1, got {p}")

    # Check that priors sum to 1 (with tolerance for floating point)
    prior_sum = sum(prior_probs)
    if not np.isclose(prior_sum, 1.0, atol=1e-6):
        raise ValueError(f"prior_probs must sum to 1, got {prior_sum}")

    n = len(prior_probs)
    steps = []
    steps.append("**Law of Total Probability Calculation**")
    steps.append("")
    steps.append("Formula: P(A) = Σ P(A|Bᵢ) × P(Bᵢ)")
    steps.append("")
    steps.append("If B₁, B₂, ..., Bₙ form a partition of the sample space")
    steps.append("(mutually exclusive and exhaustive events), then:")
    steps.append("")
    steps.append("P(A) = P(A|B₁)P(B₁) + P(A|B₂)P(B₂) + ... + P(A|Bₙ)P(Bₙ)")
    steps.append("")
    steps.append(f"Given {n} partition events:")
    steps.append("")

    # Display the given values
    for i in range(n):
        steps.append(
            f"  P(B{i+1}) = {prior_probs[i]:.4f}, P(A|B{i+1}) = {conditional_probs[i]:.4f}"
        )

    steps.append("")
    steps.append(f"Verification: Σ P(Bᵢ) = {prior_sum:.6f} ✓")
    steps.append("")

    # Calculate each term
    steps.append("**Calculation:**")
    terms = []
    for i in range(n):
        term = conditional_probs[i] * prior_probs[i]
        terms.append(term)
        steps.append(
            f"  P(A|B{i+1}) × P(B{i+1}) = {conditional_probs[i]:.4f} × {prior_probs[i]:.4f} = {term:.6f}"
        )

    steps.append("")

    # Calculate total
    result = sum(terms)

    # Build the sum expression
    terms_str = " + ".join(f"{t:.6f}" for t in terms)
    steps.append(f"P(A) = {terms_str}")
    steps.append(f"P(A) = {result:.6f}")
    steps.append("")

    # Interpretation
    percentage = result * 100
    steps.append(f"**Result:** P(A) = {result:.6f} ({percentage:.2f}%)")
    steps.append("")
    steps.append(
        f"**Interpretation:** The overall probability of event A occurring is {percentage:.2f}%."
    )

    return result, steps


def check_independence(
    p_a: float, p_b: float, p_a_and_b: float
) -> Tuple[bool, List[str]]:
    """
    Check if two events A and B are independent.

    Two events A and B are independent if and only if:
    P(A∩B) = P(A) × P(B)

    Equivalently, A and B are independent if:
    P(A|B) = P(A) or P(B|A) = P(B)

    Args:
        p_a: Probability of event A
        p_b: Probability of event B
        p_a_and_b: Probability of A∩B

    Returns:
        Tuple containing:
            - Boolean indicating whether A and B are independent
            - List of step-by-step calculation strings

    Raises:
        ValueError: If probabilities are not between 0 and 1
        TypeError: If inputs are not numbers
    """
    # Input validation
    for name, value in [("p_a", p_a), ("p_b", p_b), ("p_a_and_b", p_a_and_b)]:
        if not isinstance(value, (int, float, np.floating, np.integer)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    steps = []
    steps.append("**Independence Check**")
    steps.append("")
    steps.append("Two events A and B are independent if and only if:")
    steps.append("  P(A∩B) = P(A) × P(B)")
    steps.append("")
    steps.append(f"Given:")
    steps.append(f"  - P(A) = {p_a}")
    steps.append(f"  - P(B) = {p_b}")
    steps.append(f"  - P(A∩B) = {p_a_and_b}")
    steps.append("")

    # Calculate expected intersection for independent events
    expected_intersection = p_a * p_b

    steps.append(f"Calculation:")
    steps.append(f"  P(A) × P(B) = {p_a} × {p_b} = {expected_intersection:.6f}")
    steps.append(f"  P(A∩B) = {p_a_and_b:.6f}")
    steps.append("")

    # Check independence (with tolerance for floating point)
    is_independent = np.isclose(p_a_and_b, expected_intersection, atol=1e-6)

    if is_independent:
        steps.append(f"**Result:** P(A∩B) ≈ P(A) × P(B)")
        steps.append(f"Events A and B are **INDEPENDENT**.")
        steps.append("")
        steps.append(
            "This means the occurrence of one event does not affect the probability of the other."
        )
    else:
        steps.append(f"**Result:** P(A∩B) ≠ P(A) × P(B)")
        steps.append(f"Events A and B are **DEPENDENT**.")
        steps.append("")
        steps.append(
            "This means the occurrence of one event affects the probability of the other."
        )

        # Show the direction of dependence
        if p_a_and_b > expected_intersection:
            steps.append("")
            steps.append("**Note:** P(A∩B) > P(A) × P(B)")
            steps.append(
                "Events A and B are positively correlated (tend to occur together)."
            )
        else:
            steps.append("")
            steps.append("**Note:** P(A∩B) < P(A) × P(B)")
            steps.append(
                "Events A and B are negatively correlated (tend to avoid each other)."
            )

    return is_independent, steps


def get_venn_diagram_data(p_a: float, p_b: float, p_intersection: float) -> dict:
    """
    Calculate all regions for a two-event Venn diagram.

    This function computes the probabilities for all regions in a Venn diagram
    with two events A and B:
    - Only A (A but not B)
    - Only B (B but not A)
    - Intersection (both A and B)
    - Neither (neither A nor B)

    Args:
        p_a: Probability of event A
        p_b: Probability of event B
        p_intersection: Probability of A∩B

    Returns:
        Dictionary containing:
            - 'only_a': P(A) - P(A∩B)
            - 'only_b': P(B) - P(A∩B)
            - 'intersection': P(A∩B)
            - 'neither': 1 - P(A∪B)
            - 'union': P(A∪B)

    Raises:
        ValueError: If probabilities are invalid
    """
    # Input validation (reuse from union_probability)
    for name, value in [("p_a", p_a), ("p_b", p_b), ("p_intersection", p_intersection)]:
        if not isinstance(value, (int, float, np.floating, np.integer)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    max_intersection = min(p_a, p_b)
    if p_intersection > max_intersection:
        raise ValueError(
            f"p_intersection ({p_intersection}) cannot exceed min(p_a, p_b) = {max_intersection}"
        )

    # Calculate all regions
    only_a = p_a - p_intersection
    only_b = p_b - p_intersection
    union = p_a + p_b - p_intersection
    neither = 1 - union

    return {
        "only_a": only_a,
        "only_b": only_b,
        "intersection": p_intersection,
        "neither": neither,
        "union": union,
        "p_a": p_a,
        "p_b": p_b,
    }
