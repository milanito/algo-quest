# Exercise 11 — The reading marathon

_Chapter 2 · The Pattern Hall_ &nbsp;|&nbsp; code to write: [`ex11_consecutive_sum.py`](ex11_consecutive_sum.py)

## 📖 Story

The reading club has a challenge: "Pick a row of CONSECUTIVE books on the shelf
whose page counts add up to exactly S pages." Easy on a 5-book shelf. But the
Great Library has forty thousand books per corridor...

## 🎯 Mission

```text
Write   consecutive_sum(L, S)   which returns True if the list L contains a run
of consecutive elements whose sum is exactly S (S > 0). L only contains integers
>= 0 (a book may have 0 pages: a bookmark). L is not modified.

It must also be FAST: the tests give you 40 000 elements and only a few seconds.
(Trying every run of consecutive elements will be much too slow...)
```

## 🧪 Examples

```text
>>> consecutive_sum([3, 1, 4, 2, 4], 10)     # 3 + 1 + 4 + 2
True
>>> consecutive_sum([3, 7, 6], 6)
True
>>> consecutive_sum([3, 7, 6], 9)
False
>>> consecutive_sum([], 6)
False
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 11` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Looks like a new topic, but the loop idea is the "walk with an index and decide
what to do at each step" of the previous exercises — with TWO indices this time
(the left end and the right end of the run). Keep this two-pointers idea: it
reappears in merging sorted lists (ex 21) and in the final bosses.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

First version, on paper: for each start, extend the run until the sum is too big
or equal to S. How many additions for a list of n ones and S = n + 1? Now:
since all values are >= 0, when your run is already too heavy, what could you do
that you did NOT do in your first version? Find it before coding.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  max_window_sum(L, k): the largest sum of k consecutive elements of L
(-1 if L has fewer than k elements). Solve it in ONE pass: when the window slides
one step right, one element enters and one element leaves.

---

```bash
python algo.py test 11      # run the tests
python algo.py hint 11      # a tip (one at a time, 3 in total)
python algo.py debrief 11   # unlocked when the tests pass
```
