"""Tests for exercise 02 - Is it on the shelf?.

Run them with:  python algo.py test 2
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 2


is_present = fn(EX, "is_present")
is_present_slow = fn(EX, "is_present_slow")
contains_all = fn(EX, "contains_all")


def test_slow_version_answers_correctly():
    eq(is_present_slow(7, [3, 7, 1]), True)
    eq(is_present_slow(9, [3, 7, 1]), False)
    eq(is_present_slow(9, []), False)


def test_present_and_absent():
    eq(is_present(7, [3, 7, 1]), True)
    eq(is_present(9, [3, 7, 1]), False)
    eq(is_present(9, []), False)


def test_first_and_last_positions():
    eq(is_present(3, [3, 7, 1]), True)
    eq(is_present(1, [3, 7, 1]), True)


def test_returns_a_real_boolean():
    check(is_present(3, [3]) is True, "is_present must return True (a boolean), not another value")
    check(is_present(4, [3]) is False, "is_present must return False (a boolean), not another value")


def test_stops_as_soon_as_found():
    L = Spy([5, 6, 7] + [1] * 5000)
    eq(is_present(5, L), True)
    fits(L.reads, 4, "list elements read", "Stop as soon as you have the answer: do not go on reading the rest of the list.")
    L = Spy([1] * 5000)
    L[10] = 42
    L.reset()
    eq(is_present(42, L), True)
    fits(L.reads, 13, "list elements read", "Stop as soon as you find x: do not go on reading the rest of the list.")


def test_absent_reads_each_element_at_most_once_or_twice():
    L = Spy(list(range(3000)))
    eq(is_present(-1, L), False)
    fits(L.reads, 2 * 3000 + 5, "list elements read")


def test_list_is_not_modified():
    L = [4, 5, 6]
    before = list(L)
    is_present(5, L)
    unchanged(before, L)


def test_bonus_contains_all():
    eq(contains_all([1, 2, 3, 4], [4, 2]), True)
    eq(contains_all([1, 2, 3, 4], [4, 9]), False)
    eq(contains_all([1, 2], []), True)
    eq(contains_all([], [1]), False)
