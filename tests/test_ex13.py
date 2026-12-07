"""Tests for exercise 13 - The letter census.

Run them with:  python algo.py test 13
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 13


char_histogram = fn(EX, "char_histogram")
distinct_chars = fn(EX, "distinct_chars")
most_frequent_char = fn(EX, "most_frequent_char")
is_anagram = fn(EX, "is_anagram")


def test_histogram_has_256_cells():
    eq(len(char_histogram("abc")), 256)
    eq(len(char_histogram("")), 256)


def test_histogram_counts():
    h = char_histogram("character")
    eq(h[ord("c")], 2)
    eq(h[ord("a")], 2)
    eq(h[ord("r")], 2)
    eq(h[ord("t")], 1)
    eq(h[ord("z")], 0)
    eq(sum(h), 9)


def test_extended_ascii_codes():
    h = char_histogram("a" + chr(255) + chr(0) + chr(255))
    eq(h[255], 2)
    eq(h[0], 1)
    eq(h[ord("a")], 1)


def test_distinct():
    eq(distinct_chars("character"), 6)
    eq(distinct_chars(""), 0)
    eq(distinct_chars("aaaa"), 1)
    eq(distinct_chars("Aa"), 2)


def test_most_frequent():
    eq(most_frequent_char("hello"), ("l", 2))
    eq(most_frequent_char("zzzy"), ("z", 3))


def test_tie_goes_to_smallest_code():
    eq(most_frequent_char("character"), ("a", 2))
    eq(most_frequent_char("ba"), ("a", 1))
    eq(most_frequent_char("Za"), ("Z", 1))


def test_single_character():
    eq(most_frequent_char("x"), ("x", 1))


def test_most_frequent_of_empty_text_raises():
    e = raises(most_frequent_char, "")
    check(str(e) == "empty text", 'the message must be exactly "empty text", you wrote %r' % str(e))


def test_long_text():
    text = ("abc" * 3000) + "b" * 5
    eq(most_frequent_char(text), ("b", 3005))


def test_bonus_anagrams():
    eq(is_anagram("listen", "silent"), True)
    eq(is_anagram("abc", "abd"), False)
    eq(is_anagram("aab", "abb"), False)
    eq(is_anagram("", ""), True)
    eq(is_anagram("ab", "abc"), False)
def test_control_characters_are_counted_too():
    h = char_histogram(chr(1) + chr(1) + "a")
    eq(h[1], 2)
    eq(most_frequent_char(chr(1) + chr(1) + "a"), (chr(1), 2))
    eq(most_frequent_char(chr(0) + chr(1) + chr(1)), (chr(1), 2))
