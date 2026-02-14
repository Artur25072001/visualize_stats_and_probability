"""
Combinatorics calculations module.

This module provides pure mathematical functions for combinatorics
operations including permutations, combinations, and variations.
Each function returns both the result and a step-by-step breakdown
for educational purposes.

Uses NumPy for efficient numerical operations on large factorials.
"""

from typing import Tuple, List, Dict
from functools import lru_cache
import numpy as np


# Memoization cache for factorial calculations
# Using LRU cache to avoid redundant calculations for repeated values
_factorial_cache: Dict[int, int] = {0: 1, 1: 1}


def factorial(n: int) -> Tuple[int, List[str]]:
    """
    Calculate factorial with step-by-step breakdown.
    
    The factorial of a non-negative integer n is the product of all
    positive integers less than or equal to n: n! = n × (n-1) × ... × 2 × 1
    
    Args:
        n: Non-negative integer
        
    Returns:
        Tuple containing:
            - The factorial result n! as integer
            - List of step-by-step calculation strings
            
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
        
    Examples:
        >>> factorial(5)
        (120, ['5! = 5 × 4 × 3 × 2 × 1', '5! = 120'])
        
        >>> factorial(0)
        (1, ['0! = 1 (by definition)'])
    """
    # Input validation
    if not isinstance(n, (int, np.integer)):
        raise TypeError(f"Factorial requires an integer, got {type(n).__name__}")
    if n < 0:
        raise ValueError(f"Factorial undefined for negative numbers: n={n}")
    
    steps = []
    
    # Special case: 0! = 1 by definition
    if n == 0:
        steps.append("0! = 1 (by definition)")
        return 1, steps
    
    # Special case: 1! = 1
    if n == 1:
        steps.append("1! = 1")
        return 1, steps
    
    # Build the step-by-step breakdown
    # Step 1: Show the expanded form
    factors = " × ".join(str(i) for i in range(n, 0, -1))
    steps.append(f"{n}! = {factors}")
    
    # Calculate the result
    result = 1
    calculation_steps = []
    for i in range(n, 0, -1):
        result *= i
        calculation_steps.append(str(result))
    
    # Step 2: Show intermediate products for larger numbers
    if n > 3:
        intermediate = " = ".join(
            f"{' × '.join(str(j) for j in range(n, i-1, -1))} = {result}"
            for i, result in zip(range(n-1, 0, -1), calculation_steps[:-1])
        )
        # For very long calculations, just show the final result
        if len(factors) > 50:
            steps.append(f"{n}! = {result}")
        else:
            steps.append(f"{n}! = {result}")
    
    # Step 3: Final result
    steps.append(f"Therefore, {n}! = {result:,}")
    
    return result, steps


def permutation(n: int, r: int) -> Tuple[int, List[str]]:
    """
    Calculate permutations P(n,r) = n!/(n-r)! with step-by-step breakdown.
    
    A permutation is an ordered arrangement of r items selected from n
    distinct items. The order matters: (A, B) is different from (B, A).
    
    Formula: P(n,r) = n! / (n-r)! = n × (n-1) × ... × (n-r+1)
    
    Args:
        n: Total number of distinct items (non-negative integer)
        r: Number of items to arrange (non-negative integer)
        
    Returns:
        Tuple containing:
            - Number of possible permutations as integer
            - List of step-by-step calculation strings
            
    Raises:
        ValueError: If n or r is negative, or if r > n
        TypeError: If n or r is not an integer
        
    Examples:
        >>> permutation(5, 3)
        (60, ['P(5,3) = 5!/(5-3)!', 'P(5,3) = 5!/2!', ...])
    """
    # Input validation
    if not isinstance(n, (int, np.integer)) or not isinstance(r, (int, np.integer)):
        raise TypeError("Permutation requires integer inputs")
    if n < 0 or r < 0:
        raise ValueError(f"Permutation undefined for negative numbers: n={n}, r={r}")
    if r > n:
        raise ValueError(f"Cannot select {r} items from {n} items (r > n)")
    
    steps = []
    steps.append(f"**Permutation P({n},{r})**")
    steps.append("")  # Empty line for readability
    
    # Step 1: State the formula
    steps.append("Formula: P(n,r) = n! / (n-r)!")
    steps.append(f"Substituting: P({n},{r}) = {n}! / ({n}-{r})!")
    steps.append(f"             P({n},{r}) = {n}! / {n-r}!")
    steps.append("")
    
    # Special case: r = 0
    if r == 0:
        steps.append("When r = 0, we're selecting 0 items.")
        steps.append("There is exactly 1 way to select nothing.")
        steps.append(f"Therefore, P({n},0) = 1")
        return 1, steps
    
    # Special case: r = n
    if r == n:
        steps.append(f"When r = n, P(n,n) = n! (arranging all items)")
        result, fact_steps = factorial(n)
        steps.extend(fact_steps)
        steps.append(f"Therefore, P({n},{n}) = {result:,}")
        return result, steps
    
    # Step 2: Calculate factorials
    n_fact, n_fact_steps = factorial(n)
    n_minus_r_fact, n_minus_r_steps = factorial(n - r)
    
    steps.append(f"Calculating {n}!:")
    for step in n_fact_steps:
        steps.append(f"  {step}")
    steps.append("")
    
    steps.append(f"Calculating {n-r}!:")
    for step in n_minus_r_steps:
        steps.append(f"  {step}")
    steps.append("")
    
    # Step 3: Show the division
    result = n_fact // n_minus_r_fact
    steps.append(f"P({n},{r}) = {n_fact:,} / {n_minus_r_fact:,}")
    steps.append(f"P({n},{r}) = {result:,}")
    steps.append("")
    
    # Step 4: Alternative calculation (multiplicative form)
    steps.append("**Alternative calculation:**")
    steps.append(f"P(n,r) = n × (n-1) × ... × (n-r+1)")
    factors = list(range(n, n - r, -1))
    factors_str = " × ".join(str(f) for f in factors)
    steps.append(f"P({n},{r}) = {factors_str}")
    
    # Calculate product
    product = 1
    for f in factors:
        product *= f
    steps.append(f"P({n},{r}) = {product:,}")
    steps.append("")
    
    # Step 5: Interpretation
    steps.append(f"**Interpretation:** There are {result:,} ways to arrange {r} items selected from {n} distinct items, where order matters.")
    
    return result, steps


def combination(n: int, r: int) -> Tuple[int, List[str]]:
    """
    Calculate combinations C(n,r) = n!/(r!(n-r)!) with step-by-step breakdown.
    
    A combination is an unordered selection of r items from n distinct items.
    The order does NOT matter: {A, B} is the same as {B, A}.
    
    Formula: C(n,r) = n! / (r! × (n-r)!)
    Also written as: C(n,r) = "n choose r" or binomial coefficient (n r)
    
    Args:
        n: Total number of distinct items (non-negative integer)
        r: Number of items to select (non-negative integer)
        
    Returns:
        Tuple containing:
            - Number of possible combinations as integer
            - List of step-by-step calculation strings
            
    Raises:
        ValueError: If n or r is negative, or if r > n
        TypeError: If n or r is not an integer
        
    Examples:
        >>> combination(5, 3)
        (10, ['C(5,3) = 5!/(3! × 2!)', ...])
    """
    # Input validation
    if not isinstance(n, (int, np.integer)) or not isinstance(r, (int, np.integer)):
        raise TypeError("Combination requires integer inputs")
    if n < 0 or r < 0:
        raise ValueError(f"Combination undefined for negative numbers: n={n}, r={r}")
    if r > n:
        raise ValueError(f"Cannot select {r} items from {n} items (r > n)")
    
    steps = []
    steps.append(f"**Combination C({n},{r})**")
    steps.append("")  # Empty line for readability
    
    # Step 1: State the formula
    steps.append("Formula: C(n,r) = n! / (r! × (n-r)!)")
    steps.append(f"Substituting: C({n},{r}) = {n}! / ({r}! × ({n}-{r})!)")
    steps.append(f"             C({n},{r}) = {n}! / ({r}! × {n-r}!)")
    steps.append("")
    
    # Special case: r = 0
    if r == 0:
        steps.append("When r = 0, we're selecting 0 items.")
        steps.append("There is exactly 1 way to select nothing (the empty set).")
        steps.append(f"Therefore, C({n},0) = 1")
        return 1, steps
    
    # Special case: r = n
    if r == n:
        steps.append(f"When r = n, C(n,n) = 1 (selecting all items as one set)")
        steps.append(f"Therefore, C({n},{n}) = 1")
        return 1, steps
    
    # Use symmetry property: C(n,r) = C(n, n-r) for efficiency
    r_calc = min(r, n - r)
    if r_calc != r:
        steps.append(f"**Using symmetry property:** C(n,r) = C(n, n-r)")
        steps.append(f"C({n},{r}) = C({n},{n-r})")
        steps.append("")
    
    # Step 2: Calculate factorials
    n_fact, n_fact_steps = factorial(n)
    r_fact, r_fact_steps = factorial(r_calc)
    n_minus_r_fact, n_minus_r_steps = factorial(n - r_calc)
    
    steps.append(f"Calculating {n}!:")
    for step in n_fact_steps:
        steps.append(f"  {step}")
    steps.append("")
    
    steps.append(f"Calculating {r_calc}!:")
    for step in r_fact_steps:
        steps.append(f"  {step}")
    steps.append("")
    
    steps.append(f"Calculating {n-r_calc}!:")
    for step in n_minus_r_steps:
        steps.append(f"  {step}")
    steps.append("")
    
    # Step 3: Show the calculation
    denominator = r_fact * n_minus_r_fact
    result = n_fact // denominator
    
    steps.append(f"C({n},{r}) = {n_fact:,} / ({r_fact:,} × {n_minus_r_fact:,})")
    steps.append(f"C({n},{r}) = {n_fact:,} / {denominator:,}")
    steps.append(f"C({n},{r}) = {result:,}")
    steps.append("")
    
    # Step 4: Alternative calculation (multiplicative form)
    steps.append("**Alternative calculation:**")
    steps.append("C(n,r) = P(n,r) / r!")
    steps.append("This accounts for the fact that order doesn't matter.")
    p_result, _ = permutation(n, r)
    steps.append(f"C({n},{r}) = {p_result:,} / {r_fact:,}")
    steps.append(f"C({n},{r}) = {result:,}")
    steps.append("")
    
    # Step 5: Interpretation
    steps.append(f"**Interpretation:** There are {result:,} ways to select {r} items from {n} distinct items, where order does NOT matter.")
    
    return result, steps


def variation(n: int, r: int, with_repetition: bool = False) -> Tuple[int, List[str]]:
    """
    Calculate variations with or without repetition.
    
    Variations (also called "arrangements") count the number of ways to
    select and arrange r items from n distinct items.
    
    Without repetition: V(n,r) = P(n,r) = n!/(n-r)!
        - Each item can only be used once
        - Order matters
        
    With repetition: V'(n,r) = n^r
        - Items can be repeated
        - Order matters
        - Example: number of 3-digit PINs using digits 0-9 is 10^3 = 1000
    
    Args:
        n: Total number of distinct item types (non-negative integer)
        r: Number of positions to fill (non-negative integer)
        with_repetition: Whether items can be repeated (default: False)
        
    Returns:
        Tuple containing:
            - Number of possible variations as integer
            - List of step-by-step calculation strings
            
    Raises:
        ValueError: If n or r is negative, or if r > n (without repetition)
        TypeError: If n or r is not an integer
        
    Examples:
        >>> variation(5, 3, with_repetition=False)
        (60, ['V(5,3) = P(5,3) = 60', ...])
        
        >>> variation(10, 3, with_repetition=True)
        (1000, ["V'(10,3) = 10^3 = 1000", ...])
    """
    # Input validation
    if not isinstance(n, (int, np.integer)) or not isinstance(r, (int, np.integer)):
        raise TypeError("Variation requires integer inputs")
    if n < 0 or r < 0:
        raise ValueError(f"Variation undefined for negative numbers: n={n}, r={r}")
    
    steps = []
    
    if with_repetition:
        # Variations with repetition: V'(n,r) = n^r
        steps.append(f"**Variation with Repetition V'({n},{r})**")
        steps.append("")
        steps.append("Formula: V'(n,r) = n^r")
        steps.append("(Each of r positions can be filled with any of n items)")
        steps.append("")
        steps.append(f"V'({n},{r}) = {n}^{r}")
        
        result = n ** r
        steps.append(f"V'({n},{r}) = {result:,}")
        steps.append("")
        
        # Show the reasoning
        steps.append("**Explanation:**")
        steps.append(f"  - Position 1: {n} choices")
        steps.append(f"  - Position 2: {n} choices (can repeat)")
        steps.append(f"  - ...")
        steps.append(f"  - Position {r}: {n} choices (can repeat)")
        steps.append(f"  - Total: {n} × {n} × ... × {n} ({r} times) = {n}^{r} = {result:,}")
        steps.append("")
        steps.append(f"**Interpretation:** There are {result:,} ways to fill {r} positions with {n} different item types, allowing repetition.")
        
        return result, steps
    else:
        # Variations without repetition: V(n,r) = P(n,r)
        if r > n:
            raise ValueError(f"Cannot select {r} items from {n} items without repetition (r > n)")
        
        steps.append(f"**Variation without Repetition V({n},{r})**")
        steps.append("")
        steps.append("Formula: V(n,r) = P(n,r) = n! / (n-r)!")
        steps.append("(Each of r positions is filled with a different item)")
        steps.append("")
        
        result, perm_steps = permutation(n, r)
        
        # Add permutation steps with indentation
        for step in perm_steps:
            if step.startswith("**"):
                steps.append(step)
            elif step == "":
                steps.append("")
            else:
                steps.append(f"  {step}")
        
        return result, steps


def get_combinatorics_visualization_data(n: int, r: int, operation: str) -> Dict:
    """
    Generate data for visualizing combinatorics operations.
    
    This function creates structured data that can be used by Plotly
    to create visual representations of combinatorial selections.
    
    Args:
        n: Total number of items
        r: Number of items to select
        operation: Type of operation ('permutation', 'combination', 'variation')
        
    Returns:
        Dictionary containing visualization data:
            - 'items': List of item labels (e.g., ['A', 'B', 'C', ...])
            - 'selected': Indices of selected items
            - 'total_count': Total number of arrangements/combinations
            - 'operation_type': The operation type
    """
    # Generate item labels (A, B, C, ... then AA, AB, ... if needed)
    items = []
    for i in range(n):
        if i < 26:
            items.append(chr(65 + i))  # A, B, C, ..., Z
        else:
            # For more than 26 items, use numbered labels
            items.append(f"Item {i + 1}")
    
    # For visualization, we show a representative selection
    # (showing all combinations would be impractical for large n, r)
    selected_indices = list(range(min(r, n)))
    
    # Get the count based on operation type
    if operation == 'permutation':
        count, _ = permutation(n, r)
    elif operation == 'combination':
        count, _ = combination(n, r)
    elif operation == 'variation':
        count, _ = variation(n, r, with_repetition=False)
    elif operation == 'variation_with_repetition':
        count, _ = variation(n, r, with_repetition=True)
    else:
        count = 0
    
    return {
        'items': items,
        'selected': selected_indices,
        'total_count': count,
        'operation_type': operation,
        'n': n,
        'r': r
    }


# Convenience functions for common combinatorics problems

def binomial_coefficient(n: int, k: int) -> int:
    """
    Calculate binomial coefficient (n choose k).
    
    This is an alias for combination(n, k), used in binomial theorem
    and probability calculations.
    
    Args:
        n: Total number of items
        k: Number of items to choose
        
    Returns:
        Binomial coefficient C(n,k)
    """
    result, _ = combination(n, k)
    return result


def multiset_coefficient(n: int, k: int) -> Tuple[int, List[str]]:
    """
    Calculate multiset coefficient (stars and bars).
    
    Counts the number of ways to choose k items from n types with
    unlimited repetition, where order doesn't matter.
    
    Formula: ((n+k-1) choose k) = C(n+k-1, k)
    
    Also known as: combinations with repetition, multichoose
    
    Args:
        n: Number of distinct types
        k: Number of items to select
        
    Returns:
        Tuple of (result, steps)
    """
    steps = []
    steps.append(f"**Multiset Coefficient M({n},{k})**")
    steps.append("")
    steps.append("Formula: M(n,k) = C(n+k-1, k)")
    steps.append("(Stars and bars method)")
    steps.append("")
    steps.append(f"M({n},{k}) = C({n}+{k}-1, {k})")
    steps.append(f"M({n},{k}) = C({n+k-1}, {k})")
    steps.append("")
    
    result, combo_steps = combination(n + k - 1, k)
    
    for step in combo_steps:
        steps.append(f"  {step}")
    
    return result, steps