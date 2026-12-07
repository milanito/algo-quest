"""Tests for exercise 34 - Gold in the data.

Run them with:  python algo.py test 34
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 34


import random

max_run_sum = fn(EX, "max_run_sum")
majority_slow = fn(EX, "majority_slow")
majority = fn(EX, "majority")
max_run_bounds = fn(EX, "max_run_bounds")


def brute_max(L):
    best = None
    for i in range(len(L)):
        t = 0
        for j in range(i, len(L)):
            t += L[j]
            if best is None or t > best:
                best = t
    return best


def test_max_run_examples():
    eq(max_run_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
    eq(max_run_sum([-5, -2, -9]), -2)
    eq(max_run_sum([7]), 7)
    eq(max_run_sum([-7]), -7)
    eq(max_run_sum([1, 2, 3]), 6)
    eq(max_run_sum([5, -9, 6]), 6)
    eq(max_run_sum([5, -1, 5]), 9)


def test_max_run_random_against_brute_force():
    rnd = random.Random(34)
    for _ in range(150):
        L = [rnd.randint(-8, 8) for _ in range(rnd.randint(1, 15))]
        eq(max_run_sum(list(L)), brute_max(L))


def test_max_run_big_input_in_one_pass():
    rnd = random.Random(2)
    L = [rnd.randint(-5, 6) for _ in range(200000)]
    best = cur = L[0]
    for v in L[1:]:
        cur = max(cur + v, v)
        best = max(best, cur)
    eq(max_run_sum(L), best)


def test_max_run_reads_each_cell_a_bounded_number_of_times():
    L = Spy([1, -2, 3, 4, -1] * 2000)
    max_run_sum(L)
    fits(L.reads, 3 * len(L), "list elements read")


def test_majority_slow():
    eq(majority_slow([3, 1, 3, 3, 2, 3, 3]), 3)
    eq(majority_slow([1, 2, 3, 1, 2, 3]), None)
    eq(majority_slow([5]), 5)
    eq(majority_slow([1, 1, 2, 2]), None)
    eq(majority_slow([]), None)


def test_majority():
    eq(majority([3, 1, 3, 3, 2, 3, 3]), 3)
    eq(majority([1, 2, 3, 1, 2, 3]), None)
    eq(majority([5]), 5)
    eq(majority([1, 1, 2, 2]), None)
    eq(majority([]), None)
    eq(majority([1, 2, 1]), 1)
    eq(majority([2, 2, 1, 1, 1, 2, 2]), 2)


def test_majority_tricky_candidate_without_majority():
    eq(majority([1, 1, 2, 3, 4]), None)
    eq(majority([4, 1, 1, 2, 3, 1]), None)


def test_majority_random():
    rnd = random.Random(8)
    for _ in range(150):
        L = [rnd.randint(0, 2) for _ in range(rnd.randint(0, 15))]
        expected = None
        for v in set(L):
            if 2 * L.count(v) > len(L):
                expected = v
        eq(majority(list(L)), expected)


def test_majority_big_and_fast():
    L = [i % 7 for i in range(70000)] + [3] * 60000
    eq(majority(L), 3)


def test_majority_in_two_passes():
    L = Spy([1, 2, 3] * 1000 + [7] * 5000)
    majority(L)
    fits(L.reads, 2 * len(L) + 8, "list elements read")


def test_majority_input_unchanged():
    L = [1, 1, 2]
    majority(L)
    unchanged([1, 1, 2], L)


def test_bonus_bounds():
    eq(max_run_bounds([-2, 1, -3, 4, -1, 2, 1, -5, 4]), (3, 6))
    eq(max_run_bounds([-5, -2, -9]), (1, 1))
    eq(max_run_bounds([5]), (0, 0))
    eq(max_run_bounds([1, -1, 1]), (0, 0))
    eq(max_run_bounds([0, 5]), (0, 1))
    eq(max_run_bounds([0, 0]), (0, 0))
    eq(max_run_bounds([3, -3, 3]), (0, 0))
    eq(max_run_bounds([-1, 0, 0, 5, -9]), (1, 3))
