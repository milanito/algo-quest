"""
EXERCISE 28 - The staircase search

Instructions : README.md (in this folder)   or   python algo.py show 28
Test it      : python algo.py test 28
Stuck?       : python algo.py hint 28        (one hint at a time)
Passed?      : python algo.py debrief 28     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

from algo_quest import previous

# 🔗 your binary_search from exercise 20
binary_search = previous(20, "binary_search")


def search_rows(M, x):
    """True if x is in M: binary search on every row."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def search_matrix(M, x):
    """True if x is in M: staircase walk, at most rows + cols reads."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_less(M, x):
    """Number of cells < x, at most rows + cols + 4 reads."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kth_in_matrix(M, k):
    """BONUS: k-th smallest value (k = 1 is the smallest)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
