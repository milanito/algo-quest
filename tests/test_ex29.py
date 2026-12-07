"""Tests for exercise 29 - The living library.

Run them with:  python algo.py test 29
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 29


next_generation = fn(EX, "next_generation")
evolve = fn(EX, "evolve")
population = fn(EX, "population")
is_stable = fn(EX, "is_stable")
period = fn(EX, "period")

BLINK_H = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
BLINK_V = [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
BLOCK = [[1, 1], [1, 1]]
GLIDER = [[0, 1, 0, 0, 0],
          [0, 0, 1, 0, 0],
          [1, 1, 1, 0, 0],
          [0, 0, 0, 0, 0],
          [0, 0, 0, 0, 0]]


def test_blinker():
    G = [list(r) for r in BLINK_H]
    R = next_generation(G)
    unchanged(BLINK_H, G)  # first of all: the input must not be modified
    eq(R, BLINK_V)
    eq(next_generation(BLINK_V), BLINK_H)


def test_block_is_stable():
    eq(next_generation(BLOCK), BLOCK)


def test_everything_dies_when_alone():
    eq(next_generation([[1, 0], [0, 0]]), [[0, 0], [0, 0]])
    eq(next_generation([[1]]), [[0]])


def test_birth_with_exactly_three():
    eq(next_generation([[1, 1], [1, 0]]), [[1, 1], [1, 1]])


def test_overcrowding():
    full = [[1] * 3 for _ in range(3)]
    eq(next_generation(full), [[1, 0, 1], [0, 0, 0], [1, 0, 1]])


def test_input_is_not_modified():
    G = [list(r) for r in GLIDER]
    next_generation(G)
    unchanged(GLIDER, G)


def test_returns_new_rows():
    G = [list(r) for r in BLOCK]
    N = next_generation(G)
    N[0][0] = 7
    eq(G, BLOCK, "the result must not share rows with the input")


def test_glider_moves():
    after4 = evolve([list(r) for r in GLIDER], 4)
    eq(after4, [[0, 0, 0, 0, 0],
                [0, 0, 1, 0, 0],
                [0, 0, 0, 1, 0],
                [0, 1, 1, 1, 0],
                [0, 0, 0, 0, 0]])


def test_evolve_zero_generations():
    eq(evolve(BLINK_H, 0), BLINK_H)
    eq(evolve(BLINK_H, 2), BLINK_H)
    eq(evolve(BLINK_H, 3), BLINK_V)


def test_population():
    eq(population(GLIDER), 5)
    eq(population([[0, 0], [0, 0]]), 0)
    eq(population(BLOCK), 4)


def test_is_stable():
    eq(is_stable(BLOCK), True)
    eq(is_stable(BLINK_H), False)
    eq(is_stable([[0, 0], [0, 0]]), True)


def test_bonus_period():
    eq(period(BLINK_H, 5), 2)
    eq(period(BLOCK, 5), 1)
    eq(period(BLINK_H, 2), 2)
    eq(period(BLINK_H, 1), 0)
    eq(period([[1, 0], [0, 0]], 5), 0)
def test_one_row_and_non_square_grids():
    eq(next_generation([[1, 1, 1]]), [[0, 1, 0]])
    eq(next_generation([[0, 1, 0]]), [[0, 0, 0]])
    eq(next_generation([[1, 1, 0, 0], [1, 1, 0, 0]]), [[1, 1, 0, 0], [1, 1, 0, 0]])
    eq(population([[1, 0, 1, 1]]), 3)

def test_is_stable_one_row():
    eq(is_stable([[1, 1, 1]]), False)
    eq(is_stable([[0, 0, 0]]), True)
    eq(is_stable([[1, 1, 1], [1, 1, 1]]), False)
