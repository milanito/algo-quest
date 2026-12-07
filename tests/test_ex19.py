"""Tests for exercise 19 - The lazy mover.

Run them with:  python algo.py test 19
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 19


import random

index_of_min = fn(EX, "index_of_min")
selection_sort = fn(EX, "selection_sort")
selection_sort_max = fn(EX, "selection_sort_max")


@pytest.mark.parametrize("L,start,expected", [
    ([5, 3, 8, 3], 0, 1),
    ([5, 3, 8, 3], 1, 1),
    ([5, 3, 8, 3], 2, 3),
    ([5, 3, 8, 3], 3, 3),
    ([7], 0, 0),
    ([2, 2, 2], 0, 0),
    ([9, 8, 7, 6], 1, 3),
])
def test_index_of_min(L, start, expected):
    eq(index_of_min(L, start), expected)


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5],
])
def test_selection_sort_small(L):
    expected = sorted(L)
    is_none(selection_sort(L))
    eq(L, expected, what="list after")


def test_selection_sort_random():
    rnd = random.Random(21)
    for _ in range(60):
        L = [rnd.randint(-30, 30) for _ in range(rnd.randint(0, 40))]
        expected = sorted(L)
        selection_sort(L)
        eq(L, expected, what="list after")


def test_at_most_n_minus_one_swaps():
    rnd = random.Random(4)
    n = 200
    values = list(range(n))
    rnd.shuffle(values)
    L = Spy(values)
    selection_sort(L)
    check(L.plain() == list(range(n)), "the list is not sorted at the end (n = %d): fix correctness first, this test is about the number of writes" % n)
    fits(L.writes, 2 * (n - 1), "cell writes for n = %d (one swap writes 2 cells; at most n - 1 swaps are allowed: do not swap when the minimum is already in place)" % n)


def test_quadratic_comparisons_even_when_sorted():
    n = 100
    L, c = counted(list(range(n)))
    selection_sort(L)
    check(c.n >= n * (n - 1) // 4, "selection sort always scans the rest of the list: n(n-1)/2 comparisons even if sorted")


def test_bonus_selection_sort_max():
    rnd = random.Random(9)
    for _ in range(30):
        L = [rnd.randint(0, 25) for _ in range(rnd.randint(0, 30))]
        expected = sorted(L)
        selection_sort_max(L)
        eq(L, expected, what="list after")
