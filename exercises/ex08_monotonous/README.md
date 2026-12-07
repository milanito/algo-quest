# Exercise 08 — Up, down, or flat?

_Chapter 2 · The Pattern Hall_ &nbsp;|&nbsp; code to write: [`ex08_monotonous.py`](ex08_monotonous.py)

## 📖 Story

Welcome to the Pattern Hall. Ada shows you a wall of price curves: "A book
price that only goes up — or only goes down — is monotonous: easy to forecast.
Which curves are boring?"

## 🎯 Mission

```text
A list is MONOTONOUS if it is entirely non-decreasing (1, 2, 2, 5) OR entirely
non-increasing (9, 4, 4, 1). Constant lists count, and so do [] and [x].

Write two versions:

  monotonous_v1(L)   the quick-and-dirty one: reuse is_sorted (ex 05) and
                     reverse (ex 07). L must be EXACTLY as before when you return.
  monotonous(L)      the elegant one: a single pass, no reverse, stops as soon
                     as the answer is known (the tests spy on your reads).
```

## 🧪 Examples

```text
>>> monotonous([1, 2, 2, 5])
True
>>> monotonous([5, 5, 2, 1])
True
>>> monotonous([5, 5, 5, 5])
True
>>> monotonous([5, 5, 5, 6, 4, 3, 2, 1])
False
>>> monotonous([1, 2, 3, 2, 1])
False
>>> monotonous([])
True
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 8` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

v1 chains your previous work: is_sorted (05) + reverse (07). It works, but it
reads the list up to twice and touches it (it must put it back!). v2 is the
"real" algorithm. Same story as ex 02: reusing is quick, optimising is better.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `is_sorted(L)` (exercise 05): True if L is in increasing order (ties allowed). Stop early.
- `reverse(L)` (exercise 07): Reverse L in place. Returns nothing.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Imagine the list [4, 4, 4, 7, 6]. What is the information you must remember
while walking from the left to the right? (Hint: after seeing 4,4,4,7 what do you
already know about the whole list?) Name the variables you will need.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  strictly_monotonous(L): strictly increasing or strictly decreasing
(no equal neighbours at all; [] and [x] are fine, [5, 5] is not).

---

```bash
python algo.py test 8      # run the tests
python algo.py hint 8      # a tip (one at a time, 3 in total)
python algo.py debrief 8   # unlocked when the tests pass
```
