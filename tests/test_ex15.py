"""Tests for exercise 15 - Taking numbers apart.

Run them with:  python algo.py test 15
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 15


int_to_digits = fn(EX, "int_to_digits")
digits_to_int = fn(EX, "digits_to_int")
sum_digits = fn(EX, "sum_digits")
is_palindrome_number = fn(EX, "is_palindrome_number")
digits_in_base = fn(EX, "digits_in_base")


@pytest.mark.parametrize("n,D", [
    (0, [0]), (7, [7]), (10, [0, 1]), (1204, [4, 0, 2, 1]), (987654321, [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    (1000000, [0, 0, 0, 0, 0, 0, 1]),
])
def test_int_to_digits(n, D):
    eq(int_to_digits(n), D)


@pytest.mark.parametrize("D,n", [
    ([], 0), ([0], 0), ([4, 0, 2, 1], 1204), ([0, 1], 10), ([9], 9), ([0, 0, 3], 300),
])
def test_digits_to_int(D, n):
    eq(digits_to_int(D), n)


def test_round_trip():
    for n in (0, 5, 10, 99, 100, 123456, 90009):
        eq(digits_to_int(int_to_digits(n)), n)


def test_sum_digits():
    eq(sum_digits(0), 0)
    eq(sum_digits(1204), 7)
    eq(sum_digits(999), 27)
    eq(sum_digits(100000), 1)


def test_is_palindrome_number():
    for n in (0, 7, 11, 121, 1221, 12321, 10001):
        eq(is_palindrome_number(n), True)
    for n in (10, 12, 1231, 1220, 100):
        eq(is_palindrome_number(n), False)


def test_no_strings_allowed():
    L = int_to_digits(305)
    check(isinstance(L, list), "int_to_digits must return a list")
    for d in L:
        check(isinstance(d, int), "the digits must be integers, not characters")


def test_bonus_digits_in_base():
    eq(digits_in_base(10, 2), [0, 1, 0, 1])
    eq(digits_in_base(0, 2), [0])
    eq(digits_in_base(255, 8), [7, 7, 3])
    eq(digits_in_base(1204, 10), [4, 0, 2, 1])
def test_no_str_or_int_conversion():
    for name in ("int_to_digits", "digits_to_int", "sum_digits", "is_palindrome_number", "digits_in_base"):
        bad = calls_in(EX, name) & {"str", "int"}
        check(not bad, "%s must only use arithmetic (// and %%), not %s()" % (name, sorted(bad)[0] if bad else ""))
