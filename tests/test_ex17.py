"""Tests for exercise 17 - Caught in a loop.

Run them with:  python algo.py test 17
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 17


step = fn(EX, "step")
is_happy = fn(EX, "is_happy")
happy_below = fn(EX, "happy_below")
cycle_length = fn(EX, "cycle_length")


def test_step():
    eq(step(19), 82)
    eq(step(1), 1)
    eq(step(100), 1)
    eq(step(999), 243)


@pytest.mark.parametrize("n", [1, 7, 10, 13, 19, 23, 28, 31, 100, 986543210])
def test_happy(n):
    eq(is_happy(n), True)


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 11, 20, 89, 145, 999999999])
def test_unhappy(n):
    eq(is_happy(n), False)


def test_happy_below():
    eq(happy_below(1), [1])
    eq(happy_below(30), [1, 7, 10, 13, 19, 23, 28])
    eq(len(happy_below(1000)), 143)


def test_bonus_cycle_length():
    eq(cycle_length(4), 8)
    eq(cycle_length(89), 8)
    eq(cycle_length(2), 8)
    eq(cycle_length(19), 0)
    eq(cycle_length(1), 0)
