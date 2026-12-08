"""
EXERCISE 14 - Sorting without comparing

Instructions : README.md (in this folder)   or   python algo.py show 14
Test it      : python algo.py test 14
Stuck?       : python algo.py hint 14        (one hint at a time)
Passed?      : python algo.py debrief 14     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your earlier work
histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def counting_sort(L, size):
    """New sorted list. Values of L are in [0, size - 1]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def sort_naturals(L):
    """New sorted list of naturals; find the maximum yourself."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def sort_integers(L):
    """BONUS: new sorted list; values may be negative."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
