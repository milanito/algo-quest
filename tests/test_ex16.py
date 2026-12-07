"""Tests for exercise 16 - Hailstones.

Run them with:  python algo.py test 16
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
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


def test_length():
    eq(hailstone_length(1), 1)
    eq(hailstone_length(6), 9)
    eq(hailstone_length(7), 17)
    eq(hailstone_length(27), 112)


def test_length_does_not_need_a_list():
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
