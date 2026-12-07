"""Tests for exercise 12 - Pigeonholes.

Run them with:  python algo.py test 12
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 12


new_list = fn(EX, "new_list")
histogram = fn(EX, "histogram")
cumulative = fn(EX, "cumulative")


def test_new_list():
    eq(new_list(5, 42), [42, 42, 42, 42, 42])
    eq(new_list(0, 42), [])
    eq(new_list(1, "a"), ["a"])
    eq(new_list(3, 0), [0, 0, 0])


def test_each_call_gives_a_fresh_list():
    a = new_list(3, 0)
    b = new_list(3, 0)
    a[0] = 99
    eq(b, [0, 0, 0], "two calls must not share the same list")


def test_histogram_exam_examples():
    eq(histogram([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10), [5, 3, 3, 1, 0, 3, 0, 0, 0, 1])
    eq(histogram([1, 0, 1, 0, 1, 0, 1, 0, 1], 10), [4, 5, 0, 0, 0, 0, 0, 0, 0, 0])


def test_histogram_empty_list_gives_zeros():
    eq(histogram([], 4), [0, 0, 0, 0])


def test_histogram_last_value_of_the_range():
    eq(histogram([2, 2, 2], 3), [0, 0, 3])


def test_histogram_has_exactly_size_cells():
    eq(len(histogram([0, 1], 7)), 7)


def test_the_list_is_read_only_once():
    L = Spy([i % 10 for i in range(4000)])
    H = histogram(L, 10)
    eq(H, [400] * 10)
    fits(L.reads, 2 * 4000 + 4, "list elements read for n = 4000 (about 2 reads per element is the limit: one loop, no second pass)")


def test_big_input_is_fast():
    L = [i % 50 for i in range(200000)]
    H = histogram(L, 50)
    eq(H[7], 4000)


def test_input_is_not_modified():
    L = [3, 1, 3]
    before = list(L)
    histogram(L, 4)
    unchanged(before, L)


def test_bonus_cumulative():
    eq(cumulative([5, 3, 3, 1]), [5, 8, 11, 12])
    eq(cumulative([]), [])
    eq(cumulative([0, 0, 2]), [0, 0, 2])
def test_one_loop_reads_the_list():
    check(loops_over(EX, "histogram") <= 1, "read L with ONE loop: no second pass over L is needed")


def test_bonus_cumulative_is_a_new_list_and_input_untouched():
    H = [5, 3, 3, 1]
    C = cumulative(H)
    unchanged([5, 3, 3, 1], H, "histogram H")
    check(C is not H, "cumulative must return a NEW list")
