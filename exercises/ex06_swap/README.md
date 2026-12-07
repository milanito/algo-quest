# Exercise 06 — Swap and replace

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex06_swap.py`](ex06_swap.py)

## 📖 Story

The storm didn't only mix up the order: two shelves got mixed, and one title was
misprinted on every copy. For the first time you will not just LOOK at the shelf,
you will change it — with your own hands (in the same shelf, no photocopy!).

## 🎯 Mission

```text
Two functions that work IN PLACE: they modify the list they receive and return
NOTHING (just like Python's own  list.sort()  does).

  swap(L, i, j)             exchange the elements at positions i and j.
  replace_all(L, x, y)      every element equal to x becomes y.

Hint of vocabulary: "in place" means you must not create a new list. If your
function ends with   return something   it is probably not in place.
```

## 🧪 Examples

```text
>>> L = [10, 20, 30, 40]
>>> swap(L, 0, 3)
>>> L
[40, 20, 30, 10]

>>> L = [5, 1, 5, 2, 5]
>>> replace_all(L, 5, 0)
>>> L
[0, 1, 0, 2, 0]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 6` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

`swap` is the most important tool of the next 20 exercises: reverse (07),
insertion sort (18), selection sort (19), partition (23)...
Write it once, write it well. (Remember the temp-variable trick: you cannot
overwrite L[i] before you saved it!)



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Use two glasses: one with water, one with juice. How do you swap their contents
using only ONE extra empty glass? Now do the same with two list cells.
Write the steps on paper (3 lines), THEN code.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  rotate_left(L): in place, the first element goes to the end and all the
others move one step to the left. [1, 2, 3, 4] becomes [2, 3, 4, 1].
[] stays [] (nothing to do, no error).
(You'll need this shifting idea for sorted lists soon.)

---

```bash
python algo.py test 6      # run the tests
python algo.py hint 6      # a tip (one at a time, 3 in total)
python algo.py debrief 6   # unlocked when the tests pass
```
