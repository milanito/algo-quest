"""Tests for exercise 00 - Hello, Archivist.

Run them with:  python algo.py test 0
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 0


shelf_size = fn(EX, "shelf_size")
welcome = fn(EX, "welcome")
welcome_all = fn(EX, "welcome_all")


def test_shelf_size():
    eq(shelf_size([12, 7, 7, 30]), 4)
    eq(shelf_size([]), 0)
    eq(shelf_size(["a"]), 1)


def test_welcome():
    eq(welcome("Ada"), "Welcome to the Library, Ada!")
    eq(welcome("Grace"), "Welcome to the Library, Grace!")


def test_bonus_welcome_all():
    names = ["Ada", "Linus", "Grace"]
    eq(welcome_all(names), [welcome("Ada"), welcome("Linus"), welcome("Grace")])
    eq(welcome_all([]), [])
