"""
EXERCISE 08 - Up, down, or flat?

Instructions : README.md (in this folder)   or   python algo.py show 8
Test it      : python algo.py test 8
Stuck?       : python algo.py hint 8        (one hint at a time)
Passed?      : python algo.py debrief 8     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 tools from your previous exercises
is_sorted = previous(5, "is_sorted")
reverse = previous(7, "reverse")


def monotonous_v1(L):
    """Reuse is_sorted and reverse. L must be unchanged when you return."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def monotonous(L):
    """Single pass, early exit."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def strictly_monotonous(L):
    """BONUS: strictly increasing or strictly decreasing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
