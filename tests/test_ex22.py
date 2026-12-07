"""Tests for exercise 22 - Divide and conquer.

Run them with:  python algo.py test 22
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 22


import random

extract = fn(EX, "extract")
merge_sort = fn(EX, "merge_sort")
count_inversions = fn(EX, "count_inversions")


def test_extract():
    eq(extract([10, 20, 30, 40, 50], 1, 4), [20, 30, 40])
    eq(extract([10, 20], 0, 2), [10, 20])
    eq(extract([10, 20], 1, 1), [])
    eq(extract([], 0, 0), [])


def test_extract_gives_a_new_list():
    L = [1, 2, 3]
    R = extract(L, 0, 3)
    R[0] = 99
    eq(L, [1, 2, 3], "extract must build a NEW list")


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5], [9, 1, 8, 2, 7, 3],
])
def test_merge_sort_small(L):
    original = list(L)
    eq(merge_sort(L), sorted(original))
    unchanged(original, L)


def test_merge_sort_random():
    rnd = random.Random(22)
    for _ in range(40):
        L = [rnd.randint(-50, 50) for _ in range(rnd.randint(0, 60))]
        eq(merge_sort(list(L)), sorted(L))


def test_n_log_n_comparisons():
    rnd = random.Random(5)
    n = 4096
    values = list(range(n))
    rnd.shuffle(values)
    L, c = counted(values)
    R = merge_sort(L)
    eq(plain(R), list(range(n)))
    fits(c.n, n * 13, "comparisons for n = %d (the limit is 13 n; merge sort needs about n log2 n = 12 n)" % n)


def test_big_input():
    rnd = random.Random(8)
    L = [rnd.randint(0, 10 ** 6) for _ in range(50000)]
    eq(merge_sort(L), sorted(L))


def test_bonus_count_inversions():
    eq(count_inversions([1, 2, 3]), 0)
    eq(count_inversions([3, 2, 1]), 3)
    eq(count_inversions([2, 4, 1, 3]), 3)
    eq(count_inversions([]), 0)
    rnd = random.Random(2)
    L = [rnd.randint(0, 20) for _ in range(40)]
    brute = sum(1 for i in range(40) for j in range(i + 1, 40) if L[i] > L[j])
    eq(count_inversions(list(L)), brute)
    big = list(range(20000, 0, -1))
    eq(count_inversions(big), 20000 * 19999 // 2)
def test_merge_sort_returns_a_new_list_even_for_tiny_lists():
    for L in ([], [5]):
        R = merge_sort(L)
        check(R is not L, "merge_sort must return a NEW list, even when L has 0 or 1 element")
