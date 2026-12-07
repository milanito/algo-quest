"""Tests for exercise 36 - The Grand Median.

Run them with:  python algo.py test 36
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 36


import random

median_slow = fn(EX, "median_slow")
kth_of_two = fn(EX, "kth_of_two")
median_two = fn(EX, "median_two")
percentile_two = fn(EX, "percentile_two")


def ref(A, B):
    M = sorted(A + B)
    return (M[(len(M) - 1) // 2], M[len(M) // 2])


def test_median_slow_examples():
    eq(median_slow([1, 3, 5], [2, 4, 6, 8]), (4, 4))
    eq(median_slow([1, 2], [3, 4]), (2, 3))
    eq(median_slow([], [7]), (7, 7))
    eq(median_slow([5], []), (5, 5))
    eq(median_slow([2, 2], [2, 2]), (2, 2))


def test_median_slow_empty_raises():
    e = raises(median_slow, [], [])
    check(str(e) == "no elements", 'the message must be exactly "no elements", you wrote %r' % str(e))


def test_median_slow_keeps_inputs():
    A, B = [1, 5], [2]
    median_slow(A, B)
    unchanged([1, 5], A)
    unchanged([2], B)


def test_kth_examples():
    A, B = [1, 3, 5], [2, 4, 6, 8]
    M = sorted(A + B)
    for k in range(len(M)):
        eq(kth_of_two(A, B, k), M[k])


def test_kth_with_an_empty_list():
    eq(kth_of_two([], [4, 5, 6], 2), 6)
    eq(kth_of_two([4, 5, 6], [], 0), 4)


def test_kth_disjoint_lists():
    A = [1, 2, 3]
    B = [10, 11, 12, 13]
    M = sorted(A + B)
    for k in range(len(M)):
        eq(kth_of_two(A, B, k), M[k])
        eq(kth_of_two(B, A, k), M[k])


def test_kth_with_duplicates():
    A = [1, 1, 2, 2, 3]
    B = [1, 2, 2, 2]
    M = sorted(A + B)
    for k in range(len(M)):
        eq(kth_of_two(A, B, k), M[k])


def test_kth_random():
    rnd = random.Random(36)
    for _ in range(300):
        A = sorted(rnd.randint(0, 15) for _ in range(rnd.randint(0, 9)))
        B = sorted(rnd.randint(0, 15) for _ in range(rnd.randint(0, 9)))
        M = sorted(A + B)
        if not M:
            continue
        k = rnd.randrange(len(M))
        eq(kth_of_two(list(A), list(B), k), M[k])


def test_kth_is_logarithmic():
    n = 1 << 16
    A = Spy(list(range(0, 2 * n, 2)))
    B = Spy(list(range(1, 2 * n, 2)))
    eq(kth_of_two(A, B, n), n)
    fits(A.reads + B.reads, 4 * 17 + 20, "list elements read")


def test_kth_is_logarithmic_unbalanced():
    A = Spy(list(range(100000)))
    B = Spy([50000, 50001])
    kth_of_two(A, B, 60000)
    fits(A.reads + B.reads, 4 * 17 + 20, "list elements read")


def test_median_two():
    eq(median_two([1, 3, 5], [2, 4, 6, 8]), (4, 4))
    eq(median_two([1, 2], [3, 4]), (2, 3))
    eq(median_two([], [7]), (7, 7))
    eq(median_two([2, 2], [2, 2]), (2, 2))


def test_median_two_random_against_reference():
    rnd = random.Random(7)
    for _ in range(200):
        A = sorted(rnd.randint(0, 20) for _ in range(rnd.randint(0, 10)))
        B = sorted(rnd.randint(0, 20) for _ in range(rnd.randint(0, 10)))
        if A or B:
            eq(median_two(list(A), list(B)), ref(A, B))


def test_median_two_empty_raises():
    e = raises(median_two, [], [])
    check(str(e) == "no elements", 'the message must be exactly "no elements", you wrote %r' % str(e))


def test_median_two_huge():
    A = Spy(list(range(0, 3 * 10 ** 5, 3)))
    B = Spy(list(range(1, 3 * 10 ** 5, 3)))
    got = median_two(A, B)
    eq(got, ref(A.plain(), B.plain()))
    fits(A.reads + B.reads, 2 * (4 * 19 + 20), "list elements read")


def test_bonus_percentile():
    A, B = [1, 3, 5, 7], [2, 4, 6, 8]
    eq(percentile_two(A, B, 0), 1)
    eq(percentile_two(A, B, 100), 8)
    eq(percentile_two(A, B, 50), 4)
    e = raises(percentile_two, [], [], 50)
    check(str(e) == "no elements", 'the message must be exactly "no elements", you wrote %r' % str(e))
