"""Tests for exercise 08 - Up, down, or flat?.

Run them with:  python algo.py test 8
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 8


monotonous = fn(EX, "monotonous")
monotonous_v1 = fn(EX, "monotonous_v1")
strictly_monotonous = fn(EX, "strictly_monotonous")

CASES = [
    ([], True), ([3], True), ([1, 2, 3, 4, 5], True), ([5, 5, 5, 5], True),
    ([5, 4, 3, 2, 1], True), ([5, 5, 2, 1], True), ([1, 1, 2, 2, 2], True),
    ([5, 5, 5, 6, 4, 3, 2, 1], False), ([1, 2, 3, 2, 1], False), ([2, 1, 2], False),
    ([1, 2, 1], False), ([3, 3, 1, 3], False),
    ([1, 2, 2, 1], False), ([3, 3, 1, 1, 2], False), ([1, 2, 2, 3, 3, 2], False),
    ([4, 4, 3, 3, 4], False), ([2, 2, 3, 3, 3, 3], True),
]


@pytest.mark.parametrize("L,expected", CASES, ids=str)
def test_monotonous_examples(L, expected):
    eq(monotonous(list(L)), expected)


@pytest.mark.parametrize("L,expected", CASES, ids=str)
def test_v1_gives_the_same_answers(L, expected):
    eq(monotonous_v1(list(L)), expected)


def test_v1_puts_the_list_back_exactly_as_it_was():
    for L in ([1, 2, 3], [3, 2, 1], [1, 3, 2, 5], [4, 4, 4]):
        original = list(L)
        monotonous_v1(L)
        unchanged(original, L)


def test_monotonous_leaves_list_untouched_and_is_not_in_place():
    L = Spy([1, 2, 3, 4, 3])
    monotonous(L)
    check(L.writes == 0, "monotonous must not modify the list (no reverse needed!)")


def test_stops_as_soon_as_both_directions_are_broken():
    L = Spy([1, 2, 1] + [0] * 5000)
    eq(monotonous(L), False)
    fits(L.reads, 10, "list elements read")


def test_long_monotone_list_is_read_only_once():
    L = Spy(list(range(3000)))
    eq(monotonous(L), True)
    fits(L.reads, 4 * 3000 + 8, "list elements read")


def test_bonus_strictly_monotonous():
    eq(strictly_monotonous([1, 2, 3]), True)
    eq(strictly_monotonous([3, 2, 1]), True)
    eq(strictly_monotonous([5, 5]), False)
    eq(strictly_monotonous([1, 2, 2, 3]), False)
    eq(strictly_monotonous([]), True)
    eq(strictly_monotonous([8]), True)
