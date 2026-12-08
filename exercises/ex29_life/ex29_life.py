"""
EXERCISE 29 - The living library

Instructions : README.md (in this folder)   or   python algo.py show 29
Test it      : python algo.py test 29
Stuck?       : python algo.py hint 29        (one hint at a time)
Passed?      : python algo.py debrief 29     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your earlier work
count_neighbours = previous(27, "count_neighbours")
new_matrix = previous(24, "new_matrix")


def next_generation(G):
    """New grid after one generation. G is unchanged."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def evolve(G, n):
    """Grid after n generations."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def population(G):
    """Number of living cells."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_stable(G):
    """True if one generation does not change G."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def period(G, limit):
    """BONUS: smallest p in [1, limit] with evolve(G, p) == G, else 0."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
