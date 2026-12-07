"""Tests for exercise 07 - The mirror shelf.

Run them with:  python algo.py test 7
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 7


reverse = fn(EX, "reverse")
is_palindrome = fn(EX, "is_palindrome")


def test_odd_length():
    L = [1, 2, 3, 4, 5]
    is_none(reverse(L))
    eq(L, [5, 4, 3, 2, 1], what="list after")


def test_even_length():
    L = [1, 2, 3, 4]
    reverse(L)
    eq(L, [4, 3, 2, 1], what="list after")


def test_tiny_lists():
    L = []
    reverse(L)
    eq(L, [], what="list after")
    L = [7]
    reverse(L)
    eq(L, [7], what="list after")
    L = [1, 2]
    reverse(L)
    eq(L, [2, 1], what="list after")


def test_reversing_twice_gives_the_original():
    L = [4, 8, 15, 16, 23, 42]
    reverse(L)
    reverse(L)
    eq(L, [4, 8, 15, 16, 23, 42], what="list after")


def test_strings():
    L = ["a", "b", "c"]
    reverse(L)
    eq(L, ["c", "b", "a"], what="list after")


def test_really_in_place_no_other_list():
    L = Spy(list(range(1000)))
    reverse(L)
    eq(L.plain(), list(range(999, -1, -1)), what="list after")
    check(L.appends == 0 and L.pops == 0, "reverse must not use append/pop: the list is modified in place")
    fits(L.writes, 1000 + 2, "writes into the list (each element should move once)")


def test_bonus_palindromes():
    eq(is_palindrome([1, 2, 3, 2, 1]), True)
    eq(is_palindrome([1, 2, 2, 1]), True)
    eq(is_palindrome([1, 2, 3]), False)
    eq(is_palindrome([1, 2, 3, 1]), False)
    eq(is_palindrome([1, 2, 5, 2, 3, 1]), False)
    eq(is_palindrome([]), True)
    eq(is_palindrome([5]), True)


def test_bonus_palindrome_stops_early_and_keeps_list():
    L = Spy([1, 2] + [0] * 3000 + [3, 4])
    eq(is_palindrome(L), False)
    fits(L.reads, 6, "list elements read")
    check(L.writes == 0, "is_palindrome must not modify the list")
def test_no_other_list_is_created():
    check(not creates_list(EX, "reverse"),
          "reverse must work IN PLACE: no [] / append / new list is allowed inside it")
