"""
EXERCISE 35 - The rain and the skyline

Instructions : README.md (in this folder)   or   python algo.py show 35
Test it      : python algo.py test 35
Stuck?       : python algo.py hint 35        (one hint at a time)
Passed?      : python algo.py debrief 35     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your new_list from exercise 12
new_list = previous(12, "new_list")


def trapped_water(H):
    """Units of water trapped between the towers of H."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def largest_banner(H):
    """Area of the largest rectangle under the skyline H."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def trapped_water_one_pass(H):
    """BONUS: the same as trapped_water with O(1) extra memory."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
