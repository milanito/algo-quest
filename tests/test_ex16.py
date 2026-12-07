"""Tests for exercise 16 - Hailstones.

Run them with:  python algo.py test 16
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 16


hailstone = fn(EX, "hailstone")
hailstone_length = fn(EX, "hailstone_length")
hailstone_peak = fn(EX, "hailstone_peak")
longest_hailstone = fn(EX, "longest_hailstone")
steps_to_reach = fn(EX, "steps_to_reach")


def test_hailstone_sequences():
    eq(hailstone(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])
    eq(hailstone(1), [1])
    eq(hailstone(2), [2, 1])
    eq(hailstone(3), [3, 10, 5, 16, 8, 4, 2, 1])
    for x in hailstone(6):
        check(type(x) is int, "every term must be an integer (%r is a %s): use // 2, not / 2" % (x, type(x).__name__))


def test_length():
    eq(hailstone_length(1), 1)
    eq(hailstone_length(6), 9)
    eq(hailstone_length(7), 17)
    eq(hailstone_length(27), 112)


def test_length_of_a_very_long_sequence():
    eq(hailstone_length(837799), 525)


def test_peak():
    eq(hailstone_peak(1), 1)
    eq(hailstone_peak(6), 16)
    eq(hailstone_peak(7), 52)
    eq(hailstone_peak(27), 9232)


def test_longest():
    eq(longest_hailstone(1), 1)
    eq(longest_hailstone(10), 9)
    eq(longest_hailstone(30), 27)
    eq(longest_hailstone(1000), 871)


def test_bonus_steps_to_reach():
    eq(steps_to_reach(6, 16), 4)
    eq(steps_to_reach(6, 6), 0)
    eq(steps_to_reach(6, 1), 8)
    eq(steps_to_reach(6, 7), -1)
def test_hailstone_length_builds_no_list():
    check("hailstone" not in calls_in(EX, "hailstone_length"),
          "hailstone_length must not call hailstone (that builds the whole list): count with a variable")
    check(not creates_list(EX, "hailstone_length"),
          "hailstone_length must use a counter, not a list: no [] / append allowed inside it")


def test_longest_ties_and_bounds():
    eq(longest_hailstone(19), 18)   # 18 and 19 both have 21 terms: the smallest start wins
    eq(longest_hailstone(7), 7)     # N itself must be tried
    eq(longest_hailstone(9), 9)

def test_longest_small_bounds():
    eq(longest_hailstone(1), 1)
    eq(longest_hailstone(2), 2)
    eq(longest_hailstone(3), 3)
