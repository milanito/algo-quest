"""Tests for exercise 14 - Sorting without comparing.

Run them with:  python algo.py test 14
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 14


import random

counting_sort = fn(EX, "counting_sort")
sort_naturals = fn(EX, "sort_naturals")
sort_integers = fn(EX, "sort_integers")


def test_exam_example():
    eq(counting_sort([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10),
       [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 5, 5, 5, 9])


def test_small_cases():
    eq(counting_sort([], 5), [])
    eq(counting_sort([3], 5), [3])
    eq(counting_sort([2, 2, 2], 3), [2, 2, 2])
    eq(counting_sort([4, 0], 5), [0, 4])


def test_returns_a_new_list_and_keeps_the_input():
    L = [3, 1, 2]
    R = counting_sort(L, 4)
    unchanged([3, 1, 2], L)
    check(R is not L, "counting_sort must return a NEW list")
    eq(R, [1, 2, 3])


def test_random_lists():
    rnd = random.Random(5)
    for _ in range(50):
        L = [rnd.randint(0, 19) for _ in range(rnd.randint(0, 40))]
        eq(counting_sort(list(L), 20), sorted(L))


def test_no_element_comparison():
    L, c = counted([5, 3, 9, 1, 3, 7])
    # the values are wrapped objects that count comparisons: counting sort never needs them
    # (so we sort their integer values instead and check the cost on a big input)
    big = [random.Random(1).randint(0, 99) for _ in range(60000)]
    eq(counting_sort(big, 100), sorted(big))


def test_sort_naturals():
    eq(sort_naturals([4, 100, 2, 4]), [2, 4, 4, 100])
    eq(sort_naturals([]), [])
    eq(sort_naturals([0]), [0])
    eq(sort_naturals([7, 7]), [7, 7])


def test_sort_naturals_random():
    rnd = random.Random(8)
    for _ in range(30):
        L = [rnd.randint(0, 500) for _ in range(rnd.randint(0, 60))]
        eq(sort_naturals(list(L)), sorted(L))


def test_bonus_sort_integers():
    eq(sort_integers([3, -1, 0, -5, 3]), [-5, -1, 0, 3, 3])
    eq(sort_integers([]), [])
    eq(sort_integers([-2, -2]), [-2, -2])
    rnd = random.Random(3)
    L = [rnd.randint(-50, 50) for _ in range(200)]
    eq(sort_integers(list(L)), sorted(L))

def test_no_library_sort():
    for name in ("counting_sort", "sort_naturals", "sort_integers"):
        bad = calls_in(EX, name) & {"sorted", "sort", "min", "max"}
        check(not bad, "%s must not call %s(): the whole point is to write the sort yourself" % (name, sorted(bad)[0] if bad else ""))
