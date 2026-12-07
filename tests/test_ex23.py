"""Tests for exercise 23 - Left of the line, right of the line.

Run them with:  python algo.py test 23
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 23


import random

partition = fn(EX, "partition")
quick_sort = fn(EX, "quick_sort")
kth_smallest = fn(EX, "kth_smallest")


def check_partition(original, pivot):
    try:
        return _check_partition(original, pivot)
    except AssertionError as e:
        raise AssertionError("partition(%s, %s) did not give a valid result:\n   %s" % (original, pivot, str(e).replace("\n", "\n   ")))


def _check_partition(original, pivot):
    L = list(original)
    result = partition(L, pivot)
    check(isinstance(result, tuple) and len(result) == 2, "partition must return a pair (i, j)")
    i, j = result
    eq(sorted(L), sorted(original), "partition must keep the same elements")
    check(0 <= i <= j <= len(L), "need 0 <= i <= j <= len(L), got (%d, %d)" % (i, j))
    for k in range(0, i):
        check(L[k] < pivot, "cells before i must be < pivot, but L[%d] = %s" % (k, L[k]))
    for k in range(i, j):
        check(L[k] == pivot, "cells from i to j-1 must be == pivot, but L[%d] = %s" % (k, L[k]))
    for k in range(j, len(L)):
        check(L[k] > pivot, "cells from j on must be > pivot, but L[%d] = %s" % (k, L[k]))
    return (i, j)


def test_partition_example():
    eq(check_partition([5, 1, 5, 9, 2, 5, 7], 5), (2, 5))


@pytest.mark.parametrize("L,p", [
    ([], 3), ([3], 3), ([1], 3), ([9], 3), ([3, 3, 3], 3), ([1, 2, 3], 5), ([7, 8, 9], 1),
    ([9, 8, 7, 1, 2, 3], 5), ([4, 1, 4, 1], 4),
])
def test_partition_cases(L, p):
    check_partition(L, p)


def test_partition_random():
    rnd = random.Random(23)
    for _ in range(100):
        L = [rnd.randint(0, 8) for _ in range(rnd.randint(0, 25))]
        check_partition(L, rnd.randint(0, 9))


def test_partition_one_pass():
    n = 3000
    L = Spy([i % 7 for i in range(n)])
    partition(L, 3)
    fits(L.reads, 6 * n, "list elements read")


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5],
])
def test_quick_sort_small(L):
    expected = sorted(L)
    is_none(quick_sort(L))
    eq(L, expected, what="list after")


def test_quick_sort_random():
    rnd = random.Random(3)
    for _ in range(40):
        L = [rnd.randint(-40, 40) for _ in range(rnd.randint(0, 60))]
        expected = sorted(L)
        quick_sort(L)
        eq(L, expected, what="list after")


def test_quick_sort_on_sorted_input_stays_fast():
    n = 400
    L = list(range(n))
    quick_sort(L)
    eq(L, list(range(n)), what="list after")
    L = list(range(n, 0, -1))
    quick_sort(L)
    eq(L, list(range(1, n + 1)), what="list after")


def test_quick_sort_many_duplicates():
    L = [i % 3 for i in range(5000)]
    quick_sort(L)
    eq(L, sorted([i % 3 for i in range(5000)]), what="list after")


def test_bonus_kth_smallest():
    rnd = random.Random(12)
    for _ in range(30):
        L = [rnd.randint(0, 30) for _ in range(rnd.randint(1, 30))]
        k = rnd.randint(0, len(L) - 1)
        eq(kth_smallest(list(L), k), sorted(L)[k])
def test_bonus_kth_smallest_does_not_sort_everything():
    import random as _r
    n = 6000
    values = list(range(n))
    _r.Random(1).shuffle(values)
    L, c = counted(values)
    eq(kth_smallest(L, n // 2), n // 2)
    fits(c.n, 12 * n, "comparisons (sorting everything would need about 20 n)")
