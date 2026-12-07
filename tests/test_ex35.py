"""Tests for exercise 35 - The rain and the skyline.

Run them with:  python algo.py test 35
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 35


import random

trapped_water = fn(EX, "trapped_water")
largest_banner = fn(EX, "largest_banner")
trapped_water_one_pass = fn(EX, "trapped_water_one_pass")


def brute_water(H):
    t = 0
    for i in range(len(H)):
        t += max(0, min(max(H[:i + 1]), max(H[i:])) - H[i])
    return t


def brute_banner(H):
    best = 0
    for i in range(len(H)):
        m = H[i]
        for j in range(i, len(H)):
            m = min(m, H[j])
            best = max(best, m * (j - i + 1))
    return best


def test_water_examples():
    eq(trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
    eq(trapped_water([3, 0, 3]), 3)
    eq(trapped_water([4, 2, 0, 3, 2, 5]), 9)
    eq(trapped_water([]), 0)
    eq(trapped_water([5]), 0)
    eq(trapped_water([1, 2, 3, 4]), 0)
    eq(trapped_water([4, 3, 2, 1]), 0)


def test_water_random():
    rnd = random.Random(35)
    for _ in range(120):
        H = [rnd.randint(0, 9) for _ in range(rnd.randint(0, 14))]
        eq(trapped_water(list(H)), brute_water(H) if H else 0)


def test_water_big():
    H = [3, 0] * 50000
    eq(trapped_water(H), 3 * 49999)


def test_water_keeps_input():
    H = [3, 0, 3]
    trapped_water(H)
    unchanged([3, 0, 3], H)


def test_banner_examples():
    eq(largest_banner([2, 1, 5, 6, 2, 3]), 10)
    eq(largest_banner([4]), 4)
    eq(largest_banner([]), 0)
    eq(largest_banner([2, 4]), 4)
    eq(largest_banner([6, 2, 5, 4, 5, 1, 6]), 12)
    eq(largest_banner([0, 0]), 0)
    eq(largest_banner([3, 3, 3, 3]), 12)


def test_banner_random():
    rnd = random.Random(36)
    for _ in range(120):
        H = [rnd.randint(0, 9) for _ in range(rnd.randint(0, 14))]
        eq(largest_banner(list(H)), brute_banner(H))


def test_banner_big_staircase_is_fast():
    n = 20000
    H = list(range(1, n + 1))
    eq(largest_banner(H), brute_banner_fast(H))


def brute_banner_fast(H):
    # best rectangle of an increasing staircase: max over i of H[i] * (n - i)
    n = len(H)
    return max(H[i] * (n - i) for i in range(n))


def test_banner_big_random_is_fast():
    rnd = random.Random(9)
    H = [rnd.randint(0, 1000) for _ in range(20000)]
    got = largest_banner(H)
    check(got >= max(H), "the answer can't be smaller than the tallest single tower")


def test_bonus_one_pass():
    eq(trapped_water_one_pass([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
    eq(trapped_water_one_pass([]), 0)
    eq(trapped_water_one_pass([4, 2, 0, 3, 2, 5]), 9)
    rnd = random.Random(1)
    for _ in range(50):
        H = [rnd.randint(0, 9) for _ in range(rnd.randint(1, 14))]
        eq(trapped_water_one_pass(list(H)), brute_water(H))
