"""Tests for exercise 33 - The magic constant 6174.

Run them with:  python algo.py test 33
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 33


kaprekar_step = fn(EX, "kaprekar_step")
kaprekar_sequence = fn(EX, "kaprekar_sequence")
kaprekar_steps = fn(EX, "kaprekar_steps")
hardest_kaprekar = fn(EX, "hardest_kaprekar")
kaprekar_histogram = fn(EX, "kaprekar_histogram")


def ref_step(n):
    s = "%04d" % n
    d = sorted(s)
    return int("".join(reversed(d))) - int("".join(d))


def test_step_examples():
    eq(kaprekar_step(3524), 3087)
    eq(kaprekar_step(3087), 8352)
    eq(kaprekar_step(8352), 6174)
    eq(kaprekar_step(6174), 6174)


def test_zero_padding():
    eq(kaprekar_step(1), ref_step(1))
    eq(kaprekar_step(99), ref_step(99))
    eq(kaprekar_step(100), ref_step(100))
    eq(kaprekar_step(1000), 999)


def test_step_matches_reference_on_many_numbers():
    for n in range(0, 10000, 37):
        if len(set("%04d" % n)) > 1:
            eq(kaprekar_step(n), ref_step(n))


def test_repdigits_are_forbidden():
    for n in (0, 1111, 2222, 9999):
        e = raises(kaprekar_step, n)
        check(str(e) == "repdigit", 'the message must be exactly "repdigit", you wrote %r' % str(e))


def test_sequence():
    eq(kaprekar_sequence(3524), [3524, 3087, 8352, 6174, 6174])
    eq(kaprekar_sequence(6174), [6174, 6174])
    eq(kaprekar_sequence(1000), [1000, 999, 8991, 8082, 8532, 6174, 6174])


def test_steps():
    eq(kaprekar_steps(6174), 0)
    eq(kaprekar_steps(3524), 3)
    eq(kaprekar_steps(1000), 5)
    eq(kaprekar_steps(2111), 5)


def test_hardest():
    eq(hardest_kaprekar(), 7)


def test_bonus_histogram():
    H = kaprekar_histogram()
    eq(len(H), 8)
    eq(H[0], 1, what="H[0]")
    eq(sum(H), 9990, what="sum of H")
