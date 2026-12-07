"""Tests for exercise 32 - The shopping trip.

Run them with:  python algo.py test 32
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 32


import random

bought = fn(EX, "bought")
money_left = fn(EX, "money_left")
max_books = fn(EX, "max_books")
cheapest_basket = fn(EX, "cheapest_basket")
best_value_3 = fn(EX, "best_value_3")


def test_bought_examples():
    eq(bought([5, 3, 8, 2, 1], 12), 2)
    eq(bought([1, 1, 1], 10), 3)
    eq(bought([20, 1], 10), 0)
    eq(bought([], 10), 0)
    eq(bought([5, 5], 10), 2)


def test_bought_stops_at_first_failure():
    # the cheap last book would fit, but the robot has already stopped
    eq(bought([5, 9, 1], 10), 1)


def test_bought_reads_only_what_it_needs():
    L = Spy([3, 100] + [1] * 5000)
    eq(bought(L, 10), 1)
    fits(L.reads, 10, "list elements read")


def test_money_left():
    eq(money_left([5, 3, 8, 2, 1], 12), 4)
    eq(money_left([], 7), 7)
    eq(money_left([5, 5], 10), 0)
    eq(money_left([20], 10), 10)


def test_max_books():
    eq(max_books([5, 3, 8, 2, 1], 12), 4)
    eq(max_books([5, 5, 5], 4), 0)
    eq(max_books([], 10), 0)
    eq(max_books([1, 1, 1], 3), 3)
    eq(max_books([10, 1, 9, 2, 8, 3], 14), 4)


def test_max_books_random():
    rnd = random.Random(32)
    for _ in range(60):
        P = [rnd.randint(1, 20) for _ in range(rnd.randint(0, 10))]
        B = rnd.randint(1, 60)
        s, n, t = sorted(P), 0, 0
        for p in s:
            if t + p <= B:
                t += p
                n += 1
            else:
                break
        eq(max_books(list(P), B), n)


def test_max_books_keeps_input():
    P = [5, 3, 8]
    max_books(P, 9)
    unchanged([5, 3, 8], P)


def test_cheapest_basket():
    eq(cheapest_basket([5, 3, 8, 2, 1], 3), 6)
    eq(cheapest_basket([5, 3, 8, 2, 1], 0), 0)
    eq(cheapest_basket([5, 3, 8, 2, 1], 5), 19)
    eq(cheapest_basket([4], 1), 4)


def test_big_lists_are_fast():
    P = [(i * 37) % 1000 + 1 for i in range(50000)]
    eq(cheapest_basket(P, 10), sum(sorted(P)[:10]))


def test_bonus_best_value_3():
    eq(best_value_3([5, 4, 3], [10, 7, 6], 8), 16)
    eq(best_value_3([5, 4, 3], [10, 7, 6], 3), 6)
    eq(best_value_3([5, 4, 3], [10, 7, 6], 1), 0)
    eq(best_value_3([1, 1, 1, 1], [1, 2, 3, 4], 3), 9)
    eq(best_value_3([1, 1, 1, 1], [4, 3, 2, 1], 3), 9)
def test_price_equal_to_the_maximum():
    eq(max_books([10000, 5], 10005), 2)
    eq(cheapest_basket([10000, 10000], 2), 20000)
    eq(max_books([10000], 10000), 1)

def test_bonus_best_value_3_exact_budget():
    P = [3, 4, 5]
    V = [10, 20, 30]
    eq(best_value_3(P, V, 3), 10)
    eq(best_value_3(P, V, 7), 30)
    eq(best_value_3(P, V, 12), 60)
    eq(best_value_3(P, V, 2), 0)
