"""Tests for exercise 06 - Swap and replace.

Run them with:  python algo.py test 6
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 6


swap = fn(EX, "swap")
replace_all = fn(EX, "replace_all")
rotate_left = fn(EX, "rotate_left")


def test_swap_two_positions():
    L = [10, 20, 30, 40]
    is_none(swap(L, 0, 3))
    eq(L, [40, 20, 30, 10], what="list after")


def test_swap_neighbours_and_middle():
    L = [1, 2, 3, 4, 5]
    swap(L, 1, 2)
    eq(L, [1, 3, 2, 4, 5], what="list after")


def test_swap_same_position_changes_nothing():
    L = [1, 2, 3]
    swap(L, 1, 1)
    eq(L, [1, 2, 3], what="list after")


def test_swap_works_with_any_values():
    L = ["a", "b", "c"]
    swap(L, 0, 2)
    eq(L, ["c", "b", "a"], what="list after")


def test_replace_all_occurrences():
    L = [5, 1, 5, 2, 5]
    is_none(replace_all(L, 5, 0))
    eq(L, [0, 1, 0, 2, 0], what="list after")


def test_replace_absent_value_changes_nothing():
    L = [1, 2, 3]
    replace_all(L, 9, 0)
    eq(L, [1, 2, 3], what="list after")


def test_replace_in_empty_list():
    L = []
    replace_all(L, 1, 2)
    eq(L, [], what="list after")


def test_replace_first_and_last():
    L = [7, 1, 7]
    replace_all(L, 7, 8)
    eq(L, [8, 1, 8], what="list after")


def test_replace_x_by_x():
    L = [1, 1, 2]
    replace_all(L, 1, 1)
    eq(L, [1, 1, 2], what="list after")


def test_replace_does_not_create_lists():
    L = Spy([1, 2, 1, 2])
    replace_all(L, 1, 9)
    eq(L.plain(), [9, 2, 9, 2], what="list after")
    check(L.appends == 0 and L.pops == 0, "replace_all must modify the list in place: no append / pop needed")


def test_bonus_rotate_left():
    L = [1, 2, 3, 4]
    is_none(rotate_left(L))
    eq(L, [2, 3, 4, 1], what="list after")
    L = [9]
    rotate_left(L)
    eq(L, [9], what="list after")
    L = []
    rotate_left(L)
    eq(L, [], what="list after")
def test_bonus_rotate_two_elements():
    L = [1, 2]
    rotate_left(L)
    eq(L, [2, 1], what="list after")
