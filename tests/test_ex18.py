"""Tests for exercise 18 - Sorting a hand of cards.

Run them with:  python algo.py test 18
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 18


import random

insert_sorted = fn(EX, "insert_sorted")
insertion_sort = fn(EX, "insertion_sort")
insertion_sort_count = fn(EX, "insertion_sort_count")


@pytest.mark.parametrize("L,x,expected", [
    ([], 5, [5]),
    ([1, 4, 8, 9], 5, [1, 4, 5, 8, 9]),
    ([1, 4, 8, 9], 0, [0, 1, 4, 8, 9]),
    ([1, 4, 8, 9], 10, [1, 4, 8, 9, 10]),
    ([2, 2, 2], 2, [2, 2, 2, 2]),
    ([1, 3], 3, [1, 3, 3]),
])
def test_insert_sorted(L, x, expected):
    is_none(insert_sorted(L, x))
    eq(L, expected, what="list after")


def test_insert_in_place_keeps_same_list_object():
    L = [1, 5]
    same = L
    insert_sorted(L, 3)
    check(same is L and L == [1, 3, 5], "insert_sorted must modify the list it receives")


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [1, 2], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5],
])
def test_insertion_sort_small(L):
    expected = sorted(L)
    is_none(insertion_sort(L))
    eq(L, expected, what="list after")


def test_insertion_sort_random():
    rnd = random.Random(11)
    for _ in range(60):
        L = [rnd.randint(-20, 20) for _ in range(rnd.randint(0, 40))]
        expected = sorted(L)
        insertion_sort(L)
        eq(L, expected, what="list after")


def test_best_case_is_linear():
    L, c = counted(list(range(2000)))
    insertion_sort(L)
    fits(c.n, 4 * 2000, "comparisons on an already sorted list")


def test_worst_case_is_quadratic_but_bounded():
    n = 300
    L, c = counted(list(range(n, 0, -1)))
    insertion_sort(L)
    eq(plain(L), list(range(1, n + 1)))
    fits(c.n, n * n, "comparisons on a reversed list")


def test_bonus_count_shifts():
    eq(insertion_sort_count([1, 2, 3]), 0)
    eq(insertion_sort_count([3, 2, 1]), 3)
    L = [2, 4, 1, 3]
    eq(insertion_sort_count(L), 3)
    eq(L, [1, 2, 3, 4], what="list after")

def test_no_library_sort():
    for name in ("insert_sorted", "insertion_sort", "insertion_sort_count"):
        bad = calls_in(EX, name) & {"sorted", "sort", "min", "max"}
        check(not bad, "%s must not call %s(): the whole point is to write the sort yourself" % (name, sorted(bad)[0] if bad else ""))
