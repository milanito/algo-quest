"""
EXERCISE 27 - Dangerous neighbours

Instructions : README.md (in this folder)   or   python algo.py show 27
Test it      : python algo.py test 27
Stuck?       : python algo.py hint 27        (one hint at a time)
Passed?      : python algo.py debrief 27     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your new_matrix from exercise 24
new_matrix = previous(24, "new_matrix")


def in_grid(G, i, j):
    """True if (i, j) is inside the grid (negative positions are outside!)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_neighbours(G, i, j):
    """Number of 1 among the (up to 8) neighbours of (i, j)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def minesweeper(G):
    """Matrix of -1 (cursed) or the number of neighbouring cursed cells."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_isolated(G):
    """BONUS: number of cursed cells with no cursed neighbour."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
