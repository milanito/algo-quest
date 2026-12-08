"""
EXERCISE 02 - Is it on the shelf?

Instructions : README.md (in this folder)   or   python algo.py show 2
Test it      : python algo.py test 2
Stuck?       : python algo.py hint 2        (one hint at a time)
Passed?      : python algo.py debrief 2     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your `count` from exercise 01 (or the Library's loan copy if yours isn't ready)
count = previous(1, "count")


def is_present_slow(x, L):
    """True if x is in L. Reuse count()."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_present(x, L):
    """True if x is in L. Must stop reading as soon as x is found."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def contains_all(L, M):
    """BONUS: True if every element of M is in L."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
