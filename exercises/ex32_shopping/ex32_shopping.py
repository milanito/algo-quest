"""
EXERCISE 32 - The shopping trip

Instructions : README.md (in this folder)   or   python algo.py show 32
Test it      : python algo.py test 32
Stuck?       : python algo.py hint 32        (one hint at a time)
Passed?      : python algo.py debrief 32     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your counting_sort from exercise 14 (values must be small integers)
counting_sort = previous(14, "counting_sort")


def bought(prices, budget):
    """Number of books bought in order; stop at the first one that does not fit."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def money_left(prices, budget):
    """Money left after the in-order process of `bought`."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def max_books(prices, budget):
    """Largest number of books whose prices sum to at most budget."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def cheapest_basket(prices, k):
    """Smallest total price of k books."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def best_value_3(prices, values, budget):
    """BONUS: best total value of a basket of at most 3 books within the budget."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
