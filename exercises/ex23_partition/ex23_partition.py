"""
EXERCISE 23 - Left of the line, right of the line

Instructions : README.md (in this folder)   or   python algo.py show 23
Test it      : python algo.py test 23
Stuck?       : python algo.py hint 23        (one hint at a time)
Passed?      : python algo.py debrief 23     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 swap from exercise 6
swap = previous(6, "swap")


def partition(L, pivot_value):
    """Dutch flag, in place. Return (i, j) delimiting the zone equal to pivot_value."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def quick_sort(L):
    """Sort L in place with the partition idea. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kth_smallest(L, k):
    """BONUS: the k-th smallest element of L (k = 0 is the minimum)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
