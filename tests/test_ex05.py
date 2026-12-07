"""Tests for exercise 05 - Is the shelf in order?.

Run them with:  python algo.py test 5
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 5


is_sorted = fn(EX, "is_sorted")
is_strictly_sorted = fn(EX, "is_strictly_sorted")


def test_sorted_lists():
    eq(is_sorted([1, 5, 5, 12, 25]), True)
    eq(is_sorted([1, 2, 3]), True)


def test_unsorted_lists():
    eq(is_sorted([4, 3, 2, 1]), False)
    eq(is_sorted([1, 2, 4, 3]), False)
    eq(is_sorted([2, 1]), False)


def test_tiny_lists_are_sorted():
    eq(is_sorted([4]), True)
    eq(is_sorted([]), True)


def test_equal_elements_are_ok():
    eq(is_sorted([7, 7, 7, 7]), True)


def test_problem_at_the_very_end():
    eq(is_sorted([1, 2, 3, 4, 5, 6, 5]), False)


def test_negative_numbers():
    eq(is_sorted([-5, -3, -3, 0]), True)
    eq(is_sorted([0, -3]), False)


def test_stops_at_the_first_problem():
    L = Spy([1, 2, 3, 0] + list(range(5000)))
    eq(is_sorted(L), False)
    fits(L.reads, 10, "list elements read")


def test_whole_list_read_at_most_twice_when_sorted():
    L = Spy(list(range(4000)))
    eq(is_sorted(L), True)
    fits(L.reads, 2 * 4000 + 4, "list elements read")


def test_list_is_not_modified():
    L = [3, 1, 2]
    before = list(L)
    is_sorted(L)
    unchanged(before, L)


def test_bonus_strictly_sorted():
    eq(is_strictly_sorted([1, 2, 3]), True)
    eq(is_strictly_sorted([1, 5, 5]), False)
    eq(is_strictly_sorted([]), True)
    eq(is_strictly_sorted([9]), True)
def test_first_pair_is_checked():
    eq(is_strictly_sorted([1, 1, 2, 3]), False)
    eq(is_strictly_sorted([3, 3, 5]), False)
    eq(is_strictly_sorted([2, 1, 3]), False)
    eq(is_sorted([2, 1, 3]), False)
    eq(is_sorted([2, 1]), False)
