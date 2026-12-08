"""
EXERCISE 26 - Round and round

Instructions : README.md (in this folder)   or   python algo.py show 26
Test it      : python algo.py test 26
Stuck?       : python algo.py hint 26        (one hint at a time)
Passed?      : python algo.py debrief 26     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your new_matrix from exercise 24
new_matrix = previous(24, "new_matrix")


def spiral_order(M):
    """All elements of M in clockwise spiral order."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def spiral_matrix(rows, cols):
    """Matrix rows x cols filled with 1, 2, 3... along the clockwise spiral."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def ring_sum(M, k):
    """Sum of ring k (k = 0 is the outer ring) of the square matrix M."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def spiral_positions(rows, cols):
    """BONUS: the (row, col) pairs of a rows x cols grid, in clockwise spiral order."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
