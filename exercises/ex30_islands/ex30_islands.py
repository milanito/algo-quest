"""
EXERCISE 30 - Islands in the archive

Instructions : README.md (in this folder)   or   python algo.py show 30
Test it      : python algo.py test 30
Stuck?       : python algo.py hint 30        (one hint at a time)
Passed?      : python algo.py debrief 30     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your new_matrix from exercise 24
new_matrix = previous(24, "new_matrix")


def island_size(G, i, j):
    """Size of the island containing the land cell (i, j). G is unchanged."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_islands(G):
    """Number of islands in G. G is unchanged."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def biggest_island(G):
    """Size of the biggest island, 0 if there is none."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def shortest_path(G, start, goal):
    """BONUS: fewest moves between two land cells, -1 if unreachable."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
