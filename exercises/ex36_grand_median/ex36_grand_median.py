"""
EXERCISE 36 - The Grand Median

Instructions : README.md (in this folder)   or   python algo.py show 36
Test it      : python algo.py test 36
Stuck?       : python algo.py hint 36        (one hint at a time)
Passed?      : python algo.py debrief 36     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your merge from exercise 21
merge = previous(21, "merge")


def median_slow(A, B):
    """(lower median, upper median) of the union, with merge. Raise if empty."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kth_of_two(A, B, k):
    """Element of rank k (0 = smallest) of the union of the sorted lists A and B."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def median_two(A, B):
    """Same as median_slow, but logarithmic."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def percentile_two(A, B, p):
    """BONUS: element of rank (total - 1) * p // 100 of the union."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
