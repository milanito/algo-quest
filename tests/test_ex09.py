"""Tests for exercise 09 - Rules of the sequence.

Run them with:  python algo.py test 9
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 9


arithmetic = fn(EX, "arithmetic")
check_lucas = fn(EX, "check_lucas")
fibonacci_list = fn(EX, "fibonacci_list")


@pytest.mark.parametrize("L,ratio", [
    ([1, 2, 3, 4, 5, 6, 7], 1),
    ([5, 8, 11, 14, 17], 3),
    ([10, 7, 4], -3),
    ([3, 9], 6),
    ([1, 1, 1, 1, 1], 0),
    ([12], 0),
    ([], 0),
    ([1, 2, 4], 0),
    ([1, 2, 3, 5], 0),
    ([0, 5, 10, 15, 21], 0),
    ([4, 4, 5], 0),
], ids=str)
def test_arithmetic(L, ratio):
    eq(arithmetic(L), ratio)


def test_arithmetic_stops_at_first_difference():
    L = Spy([1, 2, 4] + [0] * 5000)
    eq(arithmetic(L), 0)
    fits(L.reads, 10, "list elements read")


@pytest.mark.parametrize("L,expected", [
    ([], True), ([5], True), ([5, 9], True),
    ([0, 1, 1, 2, 3, 5, 8], True),
    ([-2, -1, -3, -4, -7], True),
    ([-2, -1, 0, 1, 2], False),
    ([1, 1, 2, 3, 6], False),
    ([2, 3, 5, 8, 13, 21, 35], False),
    ([0, 0, 0, 0], True),
], ids=str)
def test_check_lucas(L, expected):
    eq(check_lucas(L), expected)


def test_lucas_stops_at_first_error():
    L = Spy([1, 1, 5] + [2] * 5000)
    eq(check_lucas(L), False)
    fits(L.reads, 12, "list elements read")


def test_bonus_fibonacci_list():
    eq(fibonacci_list(0), [])
    eq(fibonacci_list(1), [0])
    eq(fibonacci_list(2), [0, 1])
    eq(fibonacci_list(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])
    check(check_lucas(fibonacci_list(30)) is True, "check_lucas should accept the Fibonacci list")
def test_check_lucas_every_position():
    eq(check_lucas([1, 1, 3]), False)
    eq(check_lucas([1, 2, 4]), False)
    eq(check_lucas([1, 2, 3, 4]), False)
    eq(check_lucas([0, 1, 1, 2, 4]), False)
    eq(check_lucas([2, 1, 3, 4, 7, 11]), True)
