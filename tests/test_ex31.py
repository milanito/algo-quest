"""Tests for exercise 31 - The mysterious container.

Run them with:  python algo.py test 31
"""
import pytest  # noqa: F401
from algo_quest.testkit import (  # noqa: F401
    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,
    calls_in, creates_list, pops_with_argument, loops_over,
)

EX = 31


import random

simulate_stack = fn(EX, "simulate_stack")
simulate_queue = fn(EX, "simulate_queue")
classify = fn(EX, "classify")
min_on_top = fn(EX, "min_on_top")

S = [("in", 1), ("in", 2), ("out", 2), ("out", 1)]
Q = [("in", 1), ("in", 2), ("out", 1), ("out", 2)]
B = [("in", 1), ("out", 1), ("in", 2), ("out", 2)]
N = [("in", 1), ("in", 2), ("in", 3), ("out", 2), ("out", 1), ("out", 3)]


def test_classify_examples():
    eq(classify(S), "stack")
    eq(classify(Q), "queue")
    eq(classify(B), "both")
    eq(classify(N), "neither")


def test_empty_log_and_only_inputs():
    eq(classify([]), "both")
    eq(classify([("in", 1), ("in", 2)]), "both")
    eq(simulate_stack([]), True)
    eq(simulate_queue([]), True)


def test_stack_simulation():
    eq(simulate_stack(S), True)
    eq(simulate_stack(Q), False)
    eq(simulate_stack(B), True)
    eq(simulate_stack(N), False)


def test_queue_simulation():
    eq(simulate_queue(S), False)
    eq(simulate_queue(Q), True)
    eq(simulate_queue(B), True)
    eq(simulate_queue(N), False)


def test_interleaved():
    L = [("in", 1), ("in", 2), ("out", 2), ("in", 3), ("out", 3), ("out", 1)]
    eq(classify(L), "stack")
    L2 = [("in", 1), ("in", 2), ("out", 1), ("in", 3), ("out", 2), ("out", 3)]
    eq(classify(L2), "queue")


def test_a_queue_only_log_needs_two_items_inside():
    # with a single item inside at any time, both behaviours agree
    L = [("in", 5), ("out", 5), ("in", 6), ("out", 6), ("in", 7), ("out", 7)]
    eq(classify(L), "both")


def test_long_logs():
    n = 40000
    log = [("in", i) for i in range(n)] + [("out", i) for i in range(n)]
    eq(classify(log), "queue")
    log = [("in", i) for i in range(n)] + [("out", n - 1 - i) for i in range(n)]
    eq(classify(log), "stack")


def test_random_logs_against_reference():
    rnd = random.Random(31)
    for _ in range(80):
        log, inside, nxt = [], [], 0
        for _ in range(rnd.randint(0, 14)):
            if inside and rnd.random() < 0.5:
                v = rnd.choice(inside)
                inside.remove(v)
                log.append(("out", v))
            else:
                log.append(("in", nxt))
                inside.append(nxt)
                nxt += 1
        st, qu, a, b = [], [], True, True
        for op, v in log:
            if op == "in":
                st.append(v)
                qu.append(v)
            else:
                if not st or st.pop() != v:
                    a = False
                    break
        st2, qu2 = [], []
        for op, v in log:
            if op == "in":
                qu2.append(v)
            else:
                if not qu2 or qu2.pop(0) != v:
                    b = False
                    break
        expected = "both" if a and b else "stack" if a else "queue" if b else "neither"
        eq(classify(list(log)), expected)


def test_log_not_modified():
    log = list(S)
    classify(log)
    unchanged(S, log)


def test_bonus_min_on_top():
    eq(min_on_top([]), None)
    eq(min_on_top([("in", 5), ("in", 3), ("out", 3), ("out", 5)]), 3)
    eq(min_on_top([("in", 5), ("in", 9), ("out", 9)]), 5)
    eq(min_on_top([("in", 4), ("out", 4)]), 4)
def test_queue_does_not_remove_from_the_front():
    check(not pops_with_argument(EX, "simulate_queue"),
          "simulate_queue must not use pop(0): keep a `head` index instead (and pop(0) is O(n))")
