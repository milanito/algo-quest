"""Tests for exercise 11 - The reading marathon.

Run them with:  python algo.py test 11
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 11


import random

consecutive_sum = fn(EX, "consecutive_sum")
max_window_sum = fn(EX, "max_window_sum")


def brute(L, S):
    for i in range(len(L)):
        t = 0
        for j in range(i, len(L)):
            t += L[j]
            if t == S:
                return True
    return False


def test_exam_examples():
    eq(consecutive_sum([3, 1, 4, 2, 4], 10), True)
    eq(consecutive_sum([3, 7, 6], 6), True)
    eq(consecutive_sum([], 6), False)
    eq(consecutive_sum([3, 7, 6], 9), False)


def test_whole_list_and_single_element():
    eq(consecutive_sum([2, 3, 5], 10), True)
    eq(consecutive_sum([4], 4), True)
    eq(consecutive_sum([4], 5), False)


def test_with_zeros():
    eq(consecutive_sum([0, 0, 5, 0], 5), True)
    eq(consecutive_sum([5, 0, 0, 3], 8), True)
    eq(consecutive_sum([0, 0, 0], 1), False)
    eq(consecutive_sum([3, 0, 0, 4], 7), True)


def test_run_at_the_end_and_at_the_start():
    eq(consecutive_sum([9, 9, 1, 2, 3], 6), True)
    eq(consecutive_sum([1, 2, 3, 9, 9], 6), True)


def test_gap_not_allowed():
    eq(consecutive_sum([5, 100, 5], 10), False)


def test_agrees_with_brute_force_on_random_lists():
    rnd = random.Random(2024)
    for _ in range(300):
        L = [rnd.randint(0, 6) for _ in range(rnd.randint(0, 12))]
        S = rnd.randint(1, 20)
        eq(consecutive_sum(list(L), S), brute(L, S))


def test_fast_enough_on_forty_thousand_elements():
    L = [1] * 40000
    eq(consecutive_sum(L, 40001), False)
    eq(consecutive_sum(L, 39999), True)


def test_fast_enough_on_mixed_values():
    rnd = random.Random(7)
    L = [rnd.randint(0, 3) for _ in range(40000)]
    eq(consecutive_sum(L, 10 ** 9), False)


def test_list_is_not_modified():
    L = [1, 2, 3, 4]
    before = list(L)
    consecutive_sum(L, 5)
    unchanged(before, L)


def test_bonus_max_window_sum():
    eq(max_window_sum([1, 3, 2, 6, 1, 1], 3), 11)
    eq(max_window_sum([5], 1), 5)
    eq(max_window_sum([1, 2], 3), -1)
    eq(max_window_sum([1, 2, 3], 2), 5)
    eq(max_window_sum([9, 1, 1], 2), 10)
    eq(max_window_sum([1, 1, 9], 1), 9)
    eq(max_window_sum([1, 1, 9], 3), 11)
    rnd = random.Random(1)
    L = [rnd.randint(-5, 9) for _ in range(30)]
    best = max(sum(L[i:i + 4]) for i in range(len(L) - 3))
    eq(max_window_sum(L, 4), best)
    big = [1] * 40000
    eq(max_window_sum(big, 20000), 20000)
def test_bonus_window_as_long_as_the_list():
    eq(max_window_sum([1, 2, 3], 3), 6)
    eq(max_window_sum([5], 1), 5)
    eq(max_window_sum([-3, -1], 2), -4)
