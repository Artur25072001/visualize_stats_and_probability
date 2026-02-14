"""
Core mathematical modules for the Probability Theory Dashboard.

This package contains pure mathematical functions for various
probability and statistics calculations. Each module is designed
to be independent and testable.

Modules:
    combinatorics: Permutations, combinations, and variations
    probability: Event probability and conditional probability (future)
    random_variables: PMF, CDF, and distribution calculations (future)
    statistics: Mean, variance, and estimation methods (future)
    hypothesis_testing: P-values and statistical tests (future)
"""

from .combinatorics import (
    factorial,
    permutation,
    combination,
    variation,
    get_combinatorics_visualization_data,
    binomial_coefficient,
    multiset_coefficient,
)

__all__ = [
    "factorial",
    "permutation",
    "combination",
    "variation",
    "get_combinatorics_visualization_data",
    "binomial_coefficient",
    "multiset_coefficient",
]
