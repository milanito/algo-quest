# Exercise 34 — Gold in the data

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex34_best_run.py`](ex34_best_run.py)

## 📖 Story

The Forbidden Wing keeps a long ledger of daily gains and losses of the Library. Ada
wants two secrets from it: which stretch of days made the most money, and whether one
reader came so often that he was present for MORE THAN HALF of all visits.

## 🎯 Mission

```text
Write three functions (the list is never modified):

  max_run_sum(L)       L is a non-empty list of integers (positive or negative). Return the
                       largest sum of a NON-EMPTY run of consecutive elements.
                       It must take ONE pass: the tests use 200 000 elements.
  majority_slow(L)     the value appearing MORE THAN half of len(L) times (2 * count > len(L)), or None if there is
                       none. Slow version allowed: use count from ex 01. (Values are
                       integers, any size.)
  majority(L)          the same answer, but in ONE pass, WITHOUT any table and with only
                       O(1) extra memory (Boyer-Moore). A second pass to confirm is allowed.
```

## 🧪 Examples

```text
>>> max_run_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])     # 4 - 1 + 2 + 1
6
>>> max_run_sum([-5, -2, -9])
-2
>>> majority([3, 1, 3, 3, 2, 3, 3])
3
>>> majority([1, 2, 3, 1, 2, 3])
None
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 34` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Chapter 2's two pointers (consecutive_sum, ex 11) found a run with a given sum when
values were >= 0. Now values are negative too, so the window trick fails: you need
a new invariant. And majority_slow is count (ex 01) in a loop; the quick one needs a
real idea.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `count(x, L)` (exercise 01): Return the number of occurrences of x in L (L is not modified).

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

max_run_sum: let best_ending_here be the best sum of a run that ENDS exactly at the
current cell. How is it computed from the previous cell's value? When is it better
to start a fresh run? Trace it on the example on the whiteboard.
majority: imagine a vote where two different people cancel each other out. What is
left at the end, if a majority exists?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  max_run_bounds(L): the pair (start, end) of indexes (end included) of the first
run that has the maximum sum (smallest start, then smallest end on ties).
Careful: a run whose sum is exactly 0 can still be extended to the left of a bigger
start, so [0, 5] gives (0, 1), not (1, 1).

---

```bash
python algo.py test 34      # run the tests
python algo.py hint 34      # a tip (one at a time, 3 in total)
python algo.py debrief 34   # unlocked when the tests pass
```
