"""Tests for exercise 26 - Round and round.

Run them with:  python algo.py test 26
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 26


spiral_order = fn(EX, "spiral_order")
spiral_matrix = fn(EX, "spiral_matrix")
spiral_positions = fn(EX, "spiral_positions")
ring_sum = fn(EX, "ring_sum")


def test_spiral_square():
    eq(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5])
    eq(spiral_order([[1, 2], [3, 4]]), [1, 2, 4, 3])
    eq(spiral_order([[7]]), [7])


def test_spiral_single_row_or_column():
    eq(spiral_order([[1, 2, 3, 4]]), [1, 2, 3, 4])
    eq(spiral_order([[1], [2], [3]]), [1, 2, 3])


def test_spiral_rectangles():
    eq(spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])
    eq(spiral_order([[1, 2], [3, 4], [5, 6], [7, 8]]), [1, 2, 4, 6, 8, 7, 5, 3])
    eq(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]), [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8])


def test_each_cell_is_read_once():
    M = [[i * 7 + j for j in range(7)] for i in range(5)]
    R = spiral_order(M)
    eq(len(R), 35)
    eq(sorted(R), list(range(35)))


def test_spiral_matrix():
    eq(spiral_matrix(3, 4), [[1, 2, 3, 4], [10, 11, 12, 5], [9, 8, 7, 6]])
    eq(spiral_matrix(1, 1), [[1]])
    eq(spiral_matrix(1, 3), [[1, 2, 3]])
    eq(spiral_matrix(3, 1), [[1], [2], [3]])
    eq(spiral_matrix(3, 3), [[1, 2, 3], [8, 9, 4], [7, 6, 5]])


def test_spiral_is_the_inverse_operation():
    for (r, c) in [(2, 5), (4, 4), (5, 3), (6, 1)]:
        eq(spiral_order(spiral_matrix(r, c)), list(range(1, r * c + 1)))


def test_ring_sum():
    M = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    eq(ring_sum(M, 0), 40)
    eq(ring_sum(M, 1), 5)
    M4 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    eq(ring_sum(M4, 0), 102)
    eq(ring_sum(M4, 1), 34)
    eq(ring_sum([[3]], 0), 3)
    eq(ring_sum([[1, 2], [3, 4]], 0), 10)

def test_bonus_spiral_positions():
    eq(spiral_positions(1, 1), [(0, 0)])
    eq(spiral_positions(2, 3), [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0)])
    eq(spiral_positions(3, 1), [(0, 0), (1, 0), (2, 0)])
    eq(len(spiral_positions(5, 4)), 20)
    eq(spiral_positions(3, 3)[8], (1, 1))
def test_ring_sum_beyond_the_centre():
    eq(ring_sum([[1, 2], [3, 4]], 1), 0)
    eq(ring_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2), 0)
