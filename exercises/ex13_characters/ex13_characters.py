"""
EXERCISE 13 - The letter census

Instructions : README.md (in this folder)   or   python algo.py show 13
Test it      : python algo.py test 13
Stuck?       : python algo.py hint 13        (one hint at a time)
Passed?      : python algo.py debrief 13     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

# 🔗 your `histogram` from exercise 12
histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def char_histogram(text):
    """256 counters: how many times each character code appears in text."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def distinct_chars(text):
    """Number of different characters in text."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def most_frequent_char(text):
    """(character, count) of the most frequent character; smallest code on a tie."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_anagram(a, b):
    """BONUS: same characters, same numbers of occurrences."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
