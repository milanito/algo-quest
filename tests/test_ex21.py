"""Tests for exercise 21 - Zipping two shelves.

Run them with:  python algo.py test 21
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 21


import random

merge = fn(EX, "merge")
merge_unique = fn(EX, "merge_unique")
common = fn(EX, "common")
merge_three = fn(EX, "merge_three")


@pytest.mark.parametrize("A,B", [
    ([1, 4, 9], [2, 3, 10, 11]), ([], []), ([], [5]), ([5], []), ([1, 2], [3, 4]), ([3, 4], [1, 2]),
    ([1, 1, 2], [1, 3]), ([2, 2], [2, 2]),
])
def test_merge(A, B):
    eq(merge(list(A), list(B)), sorted(A + B))


def test_merge_inputs_unchanged_and_new_list():
    A, B = [1, 5], [2, 6]
    R = merge(A, B)
    unchanged([1, 5], A)
    unchanged([2, 6], B)
    check(R is not A and R is not B, "merge must return a NEW list")


def test_merge_is_linear():
    n = 5000
    A, ca = counted(list(range(0, 2 * n, 2)))
    B, cb = counted(list(range(1, 2 * n, 2)))
    cb.n = 0
    R = merge(A, B)
    eq(plain(R), list(range(2 * n)))
    fits(ca.n + cb.n, 3 * 2 * n, "comparisons")


def test_merge_random():
    rnd = random.Random(17)
    for _ in range(80):
        A = sorted(rnd.randint(0, 30) for _ in range(rnd.randint(0, 15)))
        B = sorted(rnd.randint(0, 30) for _ in range(rnd.randint(0, 15)))
        eq(merge(list(A), list(B)), sorted(A + B))


def test_merge_unique():
    eq(merge_unique([1, 4, 9], [4, 5, 9]), [1, 4, 5, 9])
    eq(merge_unique([], [1, 2]), [1, 2])
    eq(merge_unique([1, 2], [1, 2]), [1, 2])
    eq(merge_unique([], []), [])
    eq(merge_unique([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6])


def test_common():
    eq(common([1, 4, 9], [4, 5, 9]), [4, 9])
    eq(common([1, 2], [3, 4]), [])
    eq(common([], [1]), [])
    eq(common([1, 4, 9], [4, 5]), [4])
    eq(common([4, 5], [1, 4, 9]), [4])
    eq(common([1, 2, 3], [3]), [3])
    eq(common([1, 2, 3], [1, 2, 3]), [1, 2, 3])
    n = 20000
    eq(len(common(list(range(0, n, 2)), list(range(0, n, 3)))), len(range(0, n, 6)))


def test_bonus_merge_three():
    eq(merge_three([1, 4], [2, 5], [0, 3, 6]), [0, 1, 2, 3, 4, 5, 6])
    eq(merge_three([], [], []), [])
    eq(merge_three([1], [], [0]), [0, 1])
def test_common_and_merge_unique_are_linear():
    n = 3000
    for f in (common, merge_unique):
        A = Spy(list(range(0, 2 * n, 2)))
        B = Spy(list(range(0, 3 * n, 3)))
        size = len(A) + len(B)  # measured BEFORE the call (a student who pops would empty the lists)
        f(A, B)
        fits(A.reads + B.reads + A.pops + B.pops, 8 * size, "list elements read by %s (lists of %d + %d cells)" % (f.__name__, n, n))

def test_long_tails():
    eq(merge([1], [2, 3, 4, 5]), [1, 2, 3, 4, 5])
    eq(merge([2, 3, 4, 5], [1]), [1, 2, 3, 4, 5])
    eq(merge_unique([1], [1, 2, 3, 4]), [1, 2, 3, 4])
    eq(merge_unique([1, 2, 3, 4], [4]), [1, 2, 3, 4])
    eq(merge_unique([1, 2, 3, 4], [0]), [0, 1, 2, 3, 4])
    eq(merge_unique([5], [1, 2, 3, 5, 7, 8]), [1, 2, 3, 5, 7, 8])
    eq(common([1, 2, 3, 4], [4]), [4])
    eq(common([4], [1, 2, 3, 4]), [4])

def test_equal_values_followed_by_more_values():
    eq(merge_unique([1, 2, 3], [1, 5]), [1, 2, 3, 5])
    eq(merge_unique([1, 5], [1, 2, 3]), [1, 2, 3, 5])
