"""Tests for exercise 25 - The magic floor.

Run them with:  python algo.py test 25
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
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
    # rows and columns all equal 6, both diagonals wrong
    eq(is_magic([[1, 2, 3], [3, 1, 2], [2, 3, 1]]), False)
    # rows and columns all equal 6, main diagonal 6 but anti-diagonal 9
    eq(is_magic([[1, 2, 3], [2, 3, 1], [3, 1, 2]]), False)
    # rows and columns all equal 6, main diagonal 9 but anti-diagonal 6
    eq(is_magic([[3, 2, 1], [1, 3, 2], [2, 1, 3]]), False)
    # rows all equal 6, diagonals 6 and 6, but the columns are wrong
    eq(is_magic([[1, 2, 3], [1, 2, 3], [1, 2, 3]]), False)
    # columns all equal 6, diagonals 6 and 6, but the rows are wrong
    eq(is_magic([[1, 1, 1], [2, 2, 2], [3, 3, 3]]), False)
    # rows and columns all equal 2, but both diagonals equal 4
    eq(is_magic([[1, 0, 1], [0, 2, 0], [1, 0, 1]]), False)


def test_is_perfect_magic():
    eq(is_perfect_magic(LUO), True)
    eq(is_perfect_magic(DURER), True)
    eq(is_perfect_magic([[2, 2, 2], [2, 2, 2], [2, 2, 2]]), False)
    eq(is_perfect_magic([[1]]), True)
    eq(is_perfect_magic([[2, 7, 6], [9, 5, 1], [4, 3, 9]]), False)
    eq(is_perfect_magic([[0, 5, 10], [5, 5, 5], [10, 5, 0]]), False)
    # a permutation of 1..4 that is NOT magic
    eq(is_perfect_magic([[1, 2], [3, 4]]), False)
    # magic, right total n*n*(n*n+1)/2, every value in range... but values repeated
    eq(is_perfect_magic([[5, 5, 5], [5, 5, 5], [5, 5, 5]]), False)
    eq(is_perfect_magic([[16, 3, 2, 13], [3, 10, 11, 10], [11, 6, 7, 10], [4, 15, 14, 1]]), False)
    # out-of-range values must be refused, not crash or wrap around
    eq(is_perfect_magic([[0]]), False)
    eq(is_perfect_magic([[2]]), False)
    eq(is_perfect_magic([[-1]]), False)


def test_matrix_not_modified():
    M = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    is_perfect_magic(M)
    unchanged([[2, 7, 6], [9, 5, 1], [4, 3, 8]], M)


def test_bonus_magic_constant():
    eq(magic_constant(1), 1)
    eq(magic_constant(3), 15)
    eq(magic_constant(4), 34)
    eq(magic_constant(5), 65)
    check(type(magic_constant(3)) is int, "magic_constant must return an integer (15), not a float (15.0): use // for the division")
