"""Tests for exercise 03 - Where exactly?.

Run them with:  python algo.py test 3
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 3


first_index = fn(EX, "first_index")
last_index = fn(EX, "last_index")
all_indexes = fn(EX, "all_indexes")


def test_first_index_basic():
    eq(first_index(7, [3, 7, 1, 7]), 1)
    eq(first_index(3, [3, 7, 1, 7]), 0)
    eq(first_index(1, [3, 7, 1]), 2)


def test_first_index_absent_or_empty():
    eq(first_index(9, [3, 7, 1, 7]), -1)
    eq(first_index(9, []), -1)


def test_last_index_basic():
    eq(last_index(7, [3, 7, 1, 7]), 3)
    eq(last_index(3, [3, 7, 1, 7]), 0)
    eq(last_index(1, [3, 7, 1]), 2)


def test_last_index_absent_or_empty():
    eq(last_index(9, [3, 7, 1, 7]), -1)
    eq(last_index(9, []), -1)


def test_when_x_is_alone_both_agree():
    eq(first_index(5, [5]), 0)
    eq(last_index(5, [5]), 0)


def test_first_index_stops_early():
    L = Spy([0, 0, 42] + [0] * 5000)
    eq(first_index(42, L), 2)
    fits(L.reads, 5, "list elements read", "Stop as soon as you have the answer: do not go on reading the rest of the list.")


def test_last_index_walks_from_the_end():
    L = Spy([0] * 5000 + [42, 0, 0])
    eq(last_index(42, L), 5000)
    fits(L.reads, 8, "list elements read", "Stop as soon as you have the answer: do not go on reading the rest of the list.")


def test_the_list_is_not_modified():
    L = [4, 5, 4]
    before = list(L)
    first_index(4, L)
    last_index(4, L)
    unchanged(before, L)


def test_bonus_all_indexes():
    eq(all_indexes(7, [3, 7, 1, 7]), [1, 3])
    eq(all_indexes(9, [3, 7]), [])
    eq(all_indexes(2, [2, 2, 2]), [0, 1, 2])
