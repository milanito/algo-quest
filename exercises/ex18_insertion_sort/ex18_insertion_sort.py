"""
EXERCISE 18 - Sorting a hand of cards

Instructions : README.md (in this folder)   or   python algo.py show 18
Test it      : python algo.py test 18
Stuck?       : python algo.py hint 18        (one hint at a time)
Passed?      : python algo.py debrief 18     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 swap from exercise 6
swap = previous(6, "swap")


def insert_sorted(L, x):
    """L is sorted: insert x in place so L stays sorted. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def insertion_sort(L):
    """Sort L in place, increasing order. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def insertion_sort_count(L):
    """BONUS: sort L in place and return the number of right-shifts done."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
