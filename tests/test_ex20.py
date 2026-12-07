"""Tests for exercise 20 - Guess the shelf.

Run them with:  python algo.py test 20
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 20


import random

binary_search = fn(EX, "binary_search")
lower_bound = fn(EX, "lower_bound")
count_sorted = fn(EX, "count_sorted")
integer_sqrt = fn(EX, "integer_sqrt")

L0 = [1, 3, 3, 5, 8, 13]


def test_binary_search_examples():
    for x in L0:
        eq(binary_search(list(L0), x), True)
    for x in (0, 2, 4, 6, 100):
        eq(binary_search(list(L0), x), False)
    eq(binary_search([], 3), False)
    eq(binary_search([3], 3), True)
    eq(binary_search([3], 4), False)


def test_lower_bound_examples():
    eq(lower_bound(L0, 3), 1)
    eq(lower_bound(L0, 4), 3)
    eq(lower_bound(L0, 0), 0)
    eq(lower_bound(L0, 13), 5)
    eq(lower_bound(L0, 100), 6)
    eq(lower_bound([], 5), 0)
    eq(lower_bound([2, 2, 2, 2], 2), 0)


def test_matches_brute_force():
    rnd = random.Random(31)
    for _ in range(100):
        n = rnd.randint(0, 20)
        L = []
        v = 0
        for _ in range(n):
            v += rnd.randint(0, 3)
            L.append(v)
        x = rnd.randint(-1, v + 2)
        first = n
        for i in range(n):
            if L[i] >= x:
                first = i
                break
        eq(lower_bound(list(L), x), first)
        eq(binary_search(list(L), x), x in L)


def test_logarithmic_reads_binary_search():
    n = 1 << 16
    L = Spy(list(range(0, 2 * n, 2)))
    eq(binary_search(L, 12345 * 2), True)
    fits(L.reads, 2 * 16 + 6, "list elements read")
    L.reset()
    eq(binary_search(L, 7), False)
    fits(L.reads, 2 * 16 + 6, "list elements read")


def test_logarithmic_reads_lower_bound():
    n = 1 << 16
    L = Spy([i // 3 for i in range(n)])
    lower_bound(L, 777)
    fits(L.reads, 2 * 16 + 6, "list elements read")


def test_count_sorted():
    eq(count_sorted([1, 3, 3, 3, 5], 3), 3)
    eq(count_sorted([1, 3, 3, 3, 5], 4), 0)
    eq(count_sorted([], 1), 0)
    eq(count_sorted([2, 2, 2], 2), 3)
    eq(count_sorted([1, 2], 9), 0)


def test_count_sorted_is_logarithmic():
    n = 1 << 16
    L = Spy([i // 1000 for i in range(n)])
    eq(count_sorted(L, 5), 1000)
    fits(L.reads, 4 * 16 + 12, "list elements read")


def test_bonus_integer_sqrt():
    eq(integer_sqrt(0), 0)
    eq(integer_sqrt(1), 1)
    eq(integer_sqrt(15), 3)
    eq(integer_sqrt(16), 4)
    eq(integer_sqrt(10 ** 12), 10 ** 6)
    eq(integer_sqrt(10 ** 12 - 1), 10 ** 6 - 1)
def test_bonus_integer_sqrt_huge():
    eq(integer_sqrt(10 ** 18), 10 ** 9)
    eq(integer_sqrt(10 ** 18 - 1), 10 ** 9 - 1)
    eq(integer_sqrt(2 * 10 ** 18), 1414213562)
