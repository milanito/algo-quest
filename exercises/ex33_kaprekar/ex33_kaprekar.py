"""
EXERCISE 33 - The magic constant 6174

Instructions : README.md (in this folder)   or   python algo.py show 33
Test it      : python algo.py test 33
Stuck?       : python algo.py hint 33        (one hint at a time)
Passed?      : python algo.py debrief 33     (unlocks when the tests pass)
Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)
"""

from algo_quest import previous

# 🔗 your earlier work
int_to_digits = previous(15, "int_to_digits")
digits_to_int = previous(15, "digits_to_int")
counting_sort = previous(14, "counting_sort")
histogram = previous(12, "histogram")


def kaprekar_step(n):
    """Biggest arrangement - smallest arrangement of the 4 digits of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kaprekar_sequence(n):
    """n, step(n), ... until a value is repeated (included)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kaprekar_steps(n):
    """Number of steps to reach 6174."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def hardest_kaprekar():
    """Largest number of steps over all allowed n in [0, 9999]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kaprekar_histogram():
    """BONUS: H[s] = number of allowed n that need exactly s steps (len(H) == 8)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
