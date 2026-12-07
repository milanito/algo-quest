"""Tests for exercise 27 - Dangerous neighbours.

Run them with:  python algo.py test 27
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 27


in_grid = fn(EX, "in_grid")
count_neighbours = fn(EX, "count_neighbours")
minesweeper = fn(EX, "minesweeper")
count_isolated = fn(EX, "count_isolated")

GRID = [[0, 1, 0],
     [0, 0, 0],
     [1, 0, 0]]


def test_in_grid():
    G = [list(r) for r in GRID]
    eq(in_grid(G, 0, 0), True)
    eq(in_grid(G, 2, 2), True)
    eq(in_grid(G, 3, 0), False)
    eq(in_grid(G, 0, 3), False)
    eq(in_grid(G, -1, 0), False)
    eq(in_grid(G, 0, -1), False)
    eq(in_grid([[1, 2, 3, 4]], 0, 3), True)
    eq(in_grid([[1, 2, 3, 4]], 1, 0), False)


def test_negative_index_trap():
    G = [list(r) for r in GRID]
    # Python would read G[-1] silently: the answer must still be False
    eq(in_grid(G, -3, 1), False)


def test_count_neighbours():
    G = [list(r) for r in GRID]
    eq(count_neighbours(G, 1, 1), 2)
    eq(count_neighbours(G, 0, 0), 1)
    eq(count_neighbours(G, 0, 1), 0)
    eq(count_neighbours(G, 2, 2), 0)
    eq(count_neighbours(G, 1, 0), 2)


def test_cell_itself_is_not_counted():
    eq(count_neighbours([[1]], 0, 0), 0)
    eq(count_neighbours([[1, 1], [1, 1]], 0, 0), 3)


def test_corner_edge_and_centre():
    full = [[1] * 3 for _ in range(3)]
    eq(count_neighbours(full, 0, 0), 3)
    eq(count_neighbours(full, 0, 1), 5)
    eq(count_neighbours(full, 1, 1), 8)


def test_minesweeper():
    G = [list(r) for r in GRID]
    eq(minesweeper(G), [[1, -1, 1], [2, 2, 1], [-1, 1, 0]])
    eq(minesweeper([[0]]), [[0]])
    eq(minesweeper([[1]]), [[-1]])
    eq(minesweeper([[0, 0, 1]]), [[0, 1, -1]])


def test_input_not_modified_and_new_matrix():
    H = [[0, 1], [1, 0]]
    R = minesweeper(H)
    unchanged([[0, 1], [1, 0]], H)
    check(R is not H, "minesweeper must return a NEW matrix")


def test_bonus_count_isolated():
    G = [list(r) for r in GRID]
    eq(count_isolated(G), 2)
    eq(count_isolated([[1, 1], [0, 0]]), 0)
    eq(count_isolated([[1, 0, 1]]), 2)
    eq(count_isolated([[0]]), 0)
