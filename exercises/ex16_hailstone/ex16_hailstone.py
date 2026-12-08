"""
EXERCISE 16 - Hailstones

Instructions : README.md (in this folder)   or   python algo.py show 16
Test it      : python algo.py test 16
Stuck?       : python algo.py hint 16        (one hint at a time)
Passed?      : python algo.py debrief 16     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your earlier work
min_max_positions = previous(4, "min_max_positions")


def hailstone(n):
    """The whole hailstone sequence of n, ending at 1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def hailstone_length(n):
    """Number of terms of the sequence (no list allowed here)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def hailstone_peak(n):
    """Highest value of the sequence of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def longest_hailstone(N):
    """Smallest start in [1, N] whose sequence is the longest."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def steps_to_reach(n, target):
    """BONUS: steps before target appears in the sequence of n, else -1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
