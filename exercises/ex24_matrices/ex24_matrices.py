"""
EXERCISE 24 - Grids of books

Instructions : README.md (in this folder)   or   python algo.py show 24
Test it      : python algo.py test 24
Stuck?       : python algo.py hint 24        (one hint at a time)
Passed?      : python algo.py debrief 24     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your new_list from exercise 12
new_list = previous(12, "new_list")


def new_matrix(rows, cols, val):
    """A rows x cols matrix filled with val, every row a different list."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def identity(n):
    """n x n identity matrix."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def transpose(M):
    """New matrix T with T[j][i] = M[i][j]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_symmetric(M):
    """True if M is square and symmetric."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def rotate_right(M):
    """BONUS: M rotated 90 degrees clockwise, as a new matrix."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
