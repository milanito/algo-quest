"""
EXERCISE 19 - The lazy mover

Instructions : README.md (in this folder)   or   python algo.py show 19
Test it      : python algo.py test 19
Stuck?       : python algo.py hint 19        (one hint at a time)
Passed?      : python algo.py debrief 19     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

swap = previous(6, "swap")


def index_of_min(L, start):
    """Index of the smallest value in L[start:], first one on a tie."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def selection_sort(L):
    """Sort L in place with at most len(L) - 1 swaps."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def selection_sort_max(L):
    """BONUS: same but building from the right (biggest to the end)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
