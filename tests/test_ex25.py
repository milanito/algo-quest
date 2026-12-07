"""Tests for exercise 25 - The magic floor.

Run them with:  python algo.py test 25
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
)

EX = 25


row_sum = fn(EX, "row_sum")
col_sum = fn(EX, "col_sum")
diagonals = fn(EX, "diagonals")
is_magic = fn(EX, "is_magic")
is_perfect_magic = fn(EX, "is_perfect_magic")
magic_constant = fn(EX, "magic_constant")

LUO = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
DURER = [[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]]


def test_row_and_col_sums():
    eq(row_sum(LUO, 0), 15)
    eq(row_sum([[1, 2, 3], [4, 5, 6], [7, 8, 10]], 2), 25)
    eq(col_sum([[1, 2, 3], [4, 5, 6], [7, 8, 10]], 2), 19)
    eq(col_sum([[5]], 0), 5)


def test_diagonals():
    eq(diagonals(LUO), (15, 15))
    eq(diagonals([[1, 2], [3, 4]]), (5, 5))
    eq(diagonals([[1, 2, 3], [4, 5, 6], [7, 8, 10]]), (16, 15))
    eq(diagonals([[7]]), (7, 7))


def test_is_magic():
    eq(is_magic(LUO), True)
    eq(is_magic(DURER), True)
    eq(is_magic([[2, 2], [2, 2]]), True)
    eq(is_magic([[1]]), True)
    eq(is_magic([[2, 7, 6], [9, 5, 1], [4, 8, 3]]), False)
    eq(is_magic([[1, 2], [3, 4]]), False)


def test_is_magic_catches_each_kind_of_error():
    # rows and columns fine, diagonals wrong
    eq(is_magic([[1, 2, 3], [3, 1, 2], [2, 3, 1]]), False)
    # rows OK (sum 6) but a column is wrong
    eq(is_magic([[1, 2, 3], [1, 2, 3], [1, 2, 3]]), False)
    # diagonals OK, a row is wrong
    eq(is_magic([[1, 0, 1], [0, 2, 0], [1, 0, 1]]), False)


def test_is_perfect_magic():
    eq(is_perfect_magic(LUO), True)
    eq(is_perfect_magic(DURER), True)
    eq(is_perfect_magic([[2, 2, 2], [2, 2, 2], [2, 2, 2]]), False)
    eq(is_perfect_magic([[1]]), True)
    eq(is_perfect_magic([[2, 7, 6], [9, 5, 1], [4, 3, 9]]), False)
    eq(is_perfect_magic([[0, 5, 10], [5, 5, 5], [10, 5, 0]]), False)


def test_matrix_not_modified():
    M = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    is_perfect_magic(M)
    unchanged([[2, 7, 6], [9, 5, 1], [4, 3, 8]], M)


def test_bonus_magic_constant():
    eq(magic_constant(1), 1)
    eq(magic_constant(3), 15)
    eq(magic_constant(4), 34)
    eq(magic_constant(5), 65)
