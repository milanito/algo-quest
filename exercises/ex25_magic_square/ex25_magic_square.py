"""
EXERCISE 25 - The magic floor

Instructions : README.md (in this folder)   or   python algo.py show 25
Test it      : python algo.py test 25
Stuck?       : python algo.py hint 25        (one hint at a time)
Passed?      : python algo.py debrief 25     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your histogram from exercise 12
histogram = previous(12, "histogram")


def row_sum(M, i):
    """Sum of row i."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def col_sum(M, j):
    """Sum of column j."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def diagonals(M):
    """(sum of main diagonal, sum of anti-diagonal)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_magic(M):
    """All rows, columns and both diagonals have the same sum."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_perfect_magic(M):
    """Magic AND contains each of 1..n*n exactly once."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def magic_constant(n):
    """BONUS: row sum of a perfect magic square of size n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
