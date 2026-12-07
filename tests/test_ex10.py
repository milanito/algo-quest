"""Tests for exercise 10 - The hill.

Run them with:  python algo.py test 10
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 10


hill = fn(EX, "hill")
count_peaks = fn(EX, "count_peaks")


@pytest.mark.parametrize("L,summit", [
    ([1, 4, 8, 12, 12, 5, 2], 12),
    ([12, 25, 40, 52], 52),
    ([15, 8, 3], 15),
    ([7], 7),
    ([4, 4], 4),
    ([1, 2, 2, 1], 2),
    ([1, 9, 3], 9),
    ([0, 1, 0], 1),
    ([5, 5, 4], 5),
])
def test_hills(L, summit):
    eq(hill(L), summit)


@pytest.mark.parametrize("L", [
    [1, 5, 10, 8, 6, 12],
    [15, 12, 11, 9, 10, 14, 16],
    [4, 4, 4],
    [1, 3, 2, 3],
    [3, 1, 2],
    [1, 2, 3, 3, 3, 2],
    [2, 1, 1, 0],
])
def test_not_hills(L):
    eq(hill(L), -1)


def test_empty_list_raises_exception():
    e = raises(hill, [])
    check(str(e) == "Empty list", 'the message must be exactly "Empty list", you wrote %r' % str(e))


def test_stops_as_soon_as_it_is_not_a_hill():
    L = Spy([1, 3, 2, 3] + [0] * 5000)
    eq(hill(L), -1)
    fits(L.reads, 14, "list elements read")


def test_list_is_not_modified():
    L = [1, 3, 2]
    before = list(L)
    hill(L)
    unchanged(before, L)


def test_bonus_count_peaks():
    eq(count_peaks([1, 3, 2, 5, 4]), 2)
    eq(count_peaks([1, 2, 3]), 0)
    eq(count_peaks([1, 3, 3, 1]), 0)
    eq(count_peaks([]), 0)
    eq(count_peaks([5, 1, 5, 1, 5]), 1)
    eq(count_peaks([9, 1, 2]), 0)
    eq(count_peaks([2, 1, 9]), 0)
    eq(count_peaks([9, 9, 1, 2, 9]), 0)
