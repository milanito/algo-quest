"""
EXERCISE 15 - Taking numbers apart

Instructions : README.md (in this folder)   or   python algo.py show 15
Test it      : python algo.py test 15
Stuck?       : python algo.py hint 15        (one hint at a time)
Passed?      : python algo.py debrief 15     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your palindrome test from exercise 7
is_palindrome = previous(7, "is_palindrome")


def int_to_digits(n):
    """Digits of n, units first. 0 -> [0]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def digits_to_int(D):
    """Number whose digits are D (units first). [] -> 0."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def sum_digits(n):
    """Sum of the digits of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_palindrome_number(n):
    """True if the digits of n form a palindrome."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def digits_in_base(n, b):
    """BONUS: digits of n in base b, units first."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
