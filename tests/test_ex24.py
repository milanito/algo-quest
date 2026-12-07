"""Tests for exercise 24 - Grids of books.

Run them with:  python algo.py test 24
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 24


new_matrix = fn(EX, "new_matrix")
identity = fn(EX, "identity")
transpose = fn(EX, "transpose")
is_symmetric = fn(EX, "is_symmetric")
rotate_right = fn(EX, "rotate_right")


def test_new_matrix_shape_and_values():
    eq(new_matrix(2, 3, 0), [[0, 0, 0], [0, 0, 0]])
    eq(new_matrix(1, 1, 7), [[7]])
    eq(new_matrix(3, 1, "x"), [["x"], ["x"], ["x"]])
    eq(new_matrix(0, 3, 0), [])


def test_rows_are_independent_lists():
    M = new_matrix(3, 3, 0)
    M[0][0] = 1
    eq(M, [[1, 0, 0], [0, 0, 0], [0, 0, 0]], "setting M[0][0] must not change the other rows!")
    check(M[0] is not M[1] and M[1] is not M[2], "every row must be a DIFFERENT list")


def test_identity():
    eq(identity(1), [[1]])
    eq(identity(3), [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    eq(identity(0), [])
    M = identity(4)
    M[1][1] = 9
    eq(M[2][2], 1)


def test_transpose():
    eq(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
    eq(transpose([[1, 2, 3]]), [[1], [2], [3]])
    eq(transpose([[1], [2]]), [[1, 2]])
    eq(transpose([[5]]), [[5]])


def test_transpose_twice_is_identity_operation():
    M = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
    eq(transpose(transpose(M)), M)


def test_transpose_keeps_input():
    M = [[1, 2], [3, 4]]
    transpose(M)
    unchanged([[1, 2], [3, 4]], M)


def test_is_symmetric():
    eq(is_symmetric([[1, 2], [2, 5]]), True)
    eq(is_symmetric([[1, 2], [3, 5]]), False)
    eq(is_symmetric([[7]]), True)
    eq(is_symmetric([[1, 2, 3], [2, 5, 6]]), False)
    eq(is_symmetric([[1, 2], [2, 5], [3, 6]]), False)
    eq(is_symmetric([[1, 2, 3], [4, 5, 6]]), False)
    eq(is_symmetric([[1, 2, 3], [2, 5, 6], [3, 6, 9]]), True)
    eq(is_symmetric(identity(5)), True)


def test_bonus_rotate_right():
    eq(rotate_right([[1, 2, 3], [4, 5, 6]]), [[4, 1], [5, 2], [6, 3]])
    eq(rotate_right([[1, 2], [3, 4]]), [[3, 1], [4, 2]])
    eq(rotate_right([[9]]), [[9]])
