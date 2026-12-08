"""
EXERCISE 17 - Caught in a loop

Instructions : README.md (in this folder)   or   python algo.py show 17
Test it      : python algo.py test 17
Stuck?       : python algo.py hint 17        (one hint at a time)
Passed?      : python algo.py debrief 17     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your earlier work
int_to_digits = previous(15, "int_to_digits")
new_list = previous(12, "new_list")


def step(n):
    """Sum of the squares of the digits of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_happy(n):
    """True if the sequence n, step(n), step(step(n)), ... reaches 1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def happy_below(N):
    """List of the happy numbers in [1, N], increasing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def cycle_length(n):
    """BONUS: length of the final cycle of a non-happy n; 0 if n is happy."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
