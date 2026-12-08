"""
EXERCISE 34 - Gold in the data

Instructions : README.md (in this folder)   or   python algo.py show 34
Test it      : python algo.py test 34
Stuck?       : python algo.py hint 34        (one hint at a time)
Passed?      : python algo.py debrief 34     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your count from exercise 1: count(x, L)
count = previous(1, "count")


def max_run_sum(L):
    """Largest sum of a non-empty run of consecutive elements, in one pass."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def majority_slow(L):
    """The value that appears more than half of len(L) times, else None. Use count."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def majority(L):
    """Same as majority_slow, with O(1) memory and two passes at most."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def max_run_bounds(L):
    """BONUS: (start, end) of the first maximum-sum run."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
