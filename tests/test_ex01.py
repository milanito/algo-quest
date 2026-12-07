"""Tests for exercise 01 - How many copies?.

Run them with:  python algo.py test 1
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 1


count = fn(EX, "count")
count_between = fn(EX, "count_between")


def test_several_occurrences():
    eq(count(7, [3, 7, 1, 7, 7]), 3)


def test_absent_value():
    eq(count(5, [3, 7, 1]), 0)


def test_empty_list():
    eq(count(5, []), 0)


def test_all_equal():
    eq(count(4, [4, 4, 4, 4]), 4)


def test_strings():
    eq(count("a", ["a", "b", "a"]), 2)


def test_first_and_last_elements_are_seen():
    eq(count(1, [1, 2, 3]), 1)
    eq(count(3, [1, 2, 3]), 1)


def test_list_is_not_modified():
    L = [5, 1, 5, 2]
    before = list(L)
    count(5, L)
    unchanged(before, L)


def test_big_list():
    L = [i % 10 for i in range(5000)]
    eq(count(3, L), 500)


def test_bonus_count_between():
    eq(count_between(3, 5, [1, 3, 4, 5, 6, 3]), 4)
    eq(count_between(10, 20, []), 0)
    eq(count_between(0, 0, [0, 1, 0]), 2)
