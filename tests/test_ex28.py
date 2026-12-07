"""Tests for exercise 28 - The staircase search.

Run them with:  python algo.py test 28
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 28


import random

search_rows = fn(EX, "search_rows")
search_matrix = fn(EX, "search_matrix")
count_less = fn(EX, "count_less")
kth_in_matrix = fn(EX, "kth_in_matrix")

M = [[1, 4, 7, 11],
     [2, 5, 8, 12],
     [3, 6, 9, 16],
     [10, 13, 14, 17]]


def spy_matrix(rows):
    S = [Spy(r) for r in rows]
    return S


def reads(S):
    return sum(r.reads for r in S)


def test_search_rows_correct():
    for row in M:
        for x in row:
            eq(search_rows(M, x), True)
    for x in (0, 15, 18, 100):
        eq(search_rows(M, x), False)


def test_search_matrix_correct():
    for row in M:
        for x in row:
            eq(search_matrix(M, x), True)
    for x in (0, 15, 18, 100, 12 + 0.5):
        eq(search_matrix(M, x), False)


def test_search_matrix_small_shapes():
    eq(search_matrix([[5]], 5), True)
    eq(search_matrix([[5]], 6), False)
    eq(search_matrix([[1, 2, 3]], 3), True)
    eq(search_matrix([[1], [2], [3]], 0), False)


def test_search_matrix_reads_only_rows_plus_cols():
    n = 200
    G = [[i + j for j in range(n)] for i in range(n)]
    S = spy_matrix(G)
    eq(search_matrix(S, 2 * n), False)
    fits(reads(S), 2 * n + 4, "cells read")
    S = spy_matrix(G)
    eq(search_matrix(S, n), True)
    fits(reads(S), 2 * n + 4, "cells read")


def test_random_matrices():
    rnd = random.Random(28)
    for _ in range(60):
        r, c = rnd.randint(1, 6), rnd.randint(1, 6)
        G = [[0] * c for _ in range(r)]
        for i in range(r):
            for j in range(c):
                up = G[i - 1][j] if i else 0
                left = G[i][j - 1] if j else 0
                G[i][j] = max(up, left) + rnd.randint(0, 3)
        x = rnd.randint(0, G[r - 1][c - 1] + 2)
        flat = [v for row in G for v in row]
        eq(search_matrix([list(rw) for rw in G], x), x in flat)
        eq(count_less([list(rw) for rw in G], x), len([v for v in flat if v < x]))


def test_count_less_examples():
    eq(count_less(M, 8), 7)
    eq(count_less(M, 1), 0)
    eq(count_less(M, 100), 16)
    eq(count_less(M, 12), 11)


def test_count_less_reads():
    n = 150
    G = [[i + j for j in range(n)] for i in range(n)]
    S = spy_matrix(G)
    count_less(S, n)
    fits(reads(S), 2 * n + 4, "cells read")


def test_bonus_kth_in_matrix():
    flat = sorted(v for row in M for v in row)
    for k in range(1, 17):
        eq(kth_in_matrix(M, k), flat[k - 1])
def test_search_rows_uses_binary_search_on_each_row():
    rows, cols = 8, 4096
    G = [Spy([i + j for j in range(cols)]) for i in range(rows)]
    eq(search_rows(G, 10 ** 9), False)
    total = sum(r.reads for r in G)
    fits(total, rows * (2 * 13 + 6), "cells read (about log2(cols) per row)",
         "search_rows must call binary_search(row, x) on each row (about log2(cols) reads per row), not scan the rows.")

def test_one_row_and_one_column():
    ROW = [[1, 3, 5, 7]]
    COL = [[1], [3], [5], [7]]
    for X in (ROW, COL):
        eq(search_matrix(X, 5), True)
        eq(search_matrix(X, 4), False)
        eq(search_rows(X, 7), True)
        eq(search_rows(X, 0), False)
        eq(count_less(X, 5), 2)
        eq(count_less(X, 100), 4)

def test_bonus_kth_one_row_or_column():
    eq(kth_in_matrix([[1, 3, 5, 7]], 3), 5)
    eq(kth_in_matrix([[1], [3], [5], [7]], 4), 7)
    eq(kth_in_matrix([[1, 3, 5, 7]], 1), 1)
