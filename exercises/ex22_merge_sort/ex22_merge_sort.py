"""
EXERCISE 22 - Divide and conquer

Instructions : README.md (in this folder)   or   python algo.py show 22
Test it      : python algo.py test 22
Stuck?       : python algo.py hint 22        (one hint at a time)
Passed?      : python algo.py debrief 22     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

from algo_quest import previous

# 🔗 your merge from exercise 21
merge = previous(21, "merge")


def extract(L, start, end):
    """New list [L[start], ..., L[end - 1]]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def merge_sort(L):
    """New sorted list, using recursion and merge."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_inversions(L):
    """BONUS: number of pairs i < j with L[i] > L[j], in O(n log n)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
