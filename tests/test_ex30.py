"""Tests for exercise 30 - Islands in the archive.

Run them with:  python algo.py test 30
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 30


import random

island_size = fn(EX, "island_size")
count_islands = fn(EX, "count_islands")
biggest_island = fn(EX, "biggest_island")
shortest_path = fn(EX, "shortest_path")

G = [[1, 1, 0, 0],
     [0, 1, 0, 1],
     [0, 0, 0, 1],
     [1, 0, 0, 1]]


def copy(M):
    return [list(r) for r in M]


def brute_islands(M):
    rows, cols = len(M), len(M[0])
    label = [[0] * cols for _ in range(rows)]
    sizes = []
    for i in range(rows):
        for j in range(cols):
            if M[i][j] == 1 and label[i][j] == 0:
                sizes.append(0)
                todo = [(i, j)]
                label[i][j] = len(sizes)
                while todo:
                    a, b = todo.pop()
                    sizes[-1] += 1
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        x, y = a + da, b + db
                        if 0 <= x < rows and 0 <= y < cols and M[x][y] == 1 and label[x][y] == 0:
                            label[x][y] = len(sizes)
                            todo.append((x, y))
    return sizes


def test_island_size():
    eq(island_size(copy(G), 0, 0), 3)
    eq(island_size(copy(G), 1, 1), 3)
    eq(island_size(copy(G), 1, 3), 3)
    eq(island_size(copy(G), 3, 0), 1)
    eq(island_size(copy(G), 0, 3), 0)   # water


def test_diagonal_is_not_connected():
    D = [[1, 0], [0, 1]]
    eq(count_islands(copy(D)), 2)
    eq(island_size(copy(D), 0, 0), 1)


def test_count_islands():
    eq(count_islands(copy(G)), 3)
    eq(count_islands([[0, 0], [0, 0]]), 0)
    eq(count_islands([[1, 1], [1, 1]]), 1)
    eq(count_islands([[1]]), 1)
    eq(count_islands([[1, 0, 1, 0, 1]]), 3)


def test_biggest_island():
    eq(biggest_island(copy(G)), 3)
    eq(biggest_island([[0]]), 0)
    eq(biggest_island([[1, 0, 1, 1]]), 2)
    eq(biggest_island([[1, 1, 1], [0, 0, 1], [1, 1, 1]]), 7)


def test_grid_is_left_unchanged():
    M = copy(G)
    count_islands(M)
    unchanged(G, M, "grid")
    biggest_island(M)
    unchanged(G, M, "grid")
    island_size(M, 0, 0)
    unchanged(G, M, "grid")


def test_random_grids_against_brute_force():
    rnd = random.Random(30)
    for _ in range(40):
        r, c = rnd.randint(1, 8), rnd.randint(1, 8)
        M = [[1 if rnd.random() < 0.5 else 0 for _ in range(c)] for _ in range(r)]
        sizes = brute_islands(M)
        eq(count_islands(copy(M)), len(sizes))
        eq(biggest_island(copy(M)), max(sizes) if sizes else 0)


def test_big_snake_does_not_blow_the_recursion_limit():
    n = 60
    M = [[1] * n for _ in range(n)]
    eq(island_size(copy(M), 0, 0), n * n)
    eq(biggest_island(copy(M)), n * n)


def test_long_corridor():
    n = 3000
    M = [[1] * n]
    eq(island_size(copy(M), 0, 0), n)


def test_bonus_shortest_path():
    M = [[1, 1, 1],
         [0, 0, 1],
         [1, 1, 1]]
    eq(shortest_path(copy(M), (0, 0), (2, 0)), 6)
    eq(shortest_path(copy(M), (0, 0), (0, 0)), 0)
    eq(shortest_path(copy(G), (0, 0), (3, 0)), -1)
    eq(shortest_path(copy(G), (0, 0), (0, 3)), -1)   # goal is water
    eq(shortest_path(copy(G), (0, 3), (0, 0)), -1)   # start is water
def test_bonus_shortest_path_asymmetric_cases():
    H = [[1, 1, 1],
         [0, 0, 1],
         [1, 1, 1]]
    eq(shortest_path(copy(H), (0, 2), (2, 0)), 4)
    eq(shortest_path(copy(H), (2, 0), (0, 2)), 4)
    eq(shortest_path(copy(H), (0, 0), (0, 1)), 1)
    eq(shortest_path(copy(H), (0, 1), (0, 0)), 1)
    eq(shortest_path(copy(H), (1, 0), (0, 0)), -1)    # start is water, while H[0][1] is land
    eq(shortest_path(copy(H), (0, 0), (1, 0)), -1)    # goal is water, while H[0][1] is land
    eq(shortest_path(copy(H), (1, 1), (0, 0)), -1)

def test_one_row_grid():
    eq(count_islands([[1, 1, 0, 1]]), 2)
    eq(biggest_island([[1, 1, 0, 1]]), 2)
    eq(island_size([[1, 1, 0, 1]], 0, 0), 2)

def test_bonus_shortest_path_one_row():
    eq(shortest_path([[1, 1, 1]], (0, 0), (0, 2)), 2)
    eq(shortest_path([[1, 0, 1]], (0, 0), (0, 2)), -1)
