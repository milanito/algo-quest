"""Tests for exercise 04 - Oldest and newest.

Run them with:  python algo.py test 4
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
)

EX = 4


min_max_positions = fn(EX, "min_max_positions")
value_range = fn(EX, "value_range")


def test_exam_example():
    eq(min_max_positions([1, 8, -2, 9, 12, -5, 0, 25, 12]), (5, 7))


def test_first_occurrence_wins_on_ties():
    eq(min_max_positions([8, 5, 8, 5, 8]), (1, 0))


def test_single_element():
    eq(min_max_positions([4]), (0, 0))


def test_all_equal():
    eq(min_max_positions([3, 3, 3]), (0, 0))


def test_sorted_and_reversed():
    eq(min_max_positions([1, 2, 3, 4]), (0, 3))
    eq(min_max_positions([4, 3, 2, 1]), (3, 0))


def test_negative_values():
    eq(min_max_positions([-3, -9, -1, -9]), (1, 2))


def test_empty_list_raises_exception():
    raises(min_max_positions, [])


def test_one_pass_only():
    L = Spy(list(range(1000)))
    min_max_positions(L)
    fits(L.reads, 4 * 1000 + 4, "list elements read")


def test_list_is_not_modified():
    L = [5, 1, 9, 1]
    before = list(L)
    min_max_positions(L)
    unchanged(before, L)


def test_bonus_value_range():
    eq(value_range([4, 10, 2]), 8)
    eq(value_range([7]), 0)
    raises(value_range, [])
