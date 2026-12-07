# Exercise 35 — The rain and the skyline

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex35_skyline.py`](ex35_skyline.py)

## 📖 Story

It rains on the rooftops of the Great Library. The roofs form a skyline of towers of
different heights; water gets trapped between them. Ada also wants to hang the biggest
possible banner between the towers. Two problems, one skyline, a very clever idea.

## 🎯 Mission

```text
H is a list of heights (integers >= 0), each tower has width 1. H may be empty (the answer is 0
for both functions).

  trapped_water(H)    after the rain, how many units of water stay between the towers?
                      The water above a tower is limited by the highest tower on its left
                      AND the highest tower on its right: min(left, right) - height, if
                      positive. (Write your own min; no min() allowed.)
                      Must handle 100 000 towers: no double loop!
  largest_banner(H)   the area of the largest rectangle that fits under the skyline: pick a
                      run of consecutive towers, the banner height is the smallest height
                      in the run, the width the length of the run. Must handle 20 000
                      towers: O(n²) is too slow, use a STACK of indexes.
```

## 🧪 Examples

```text
>>> trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
6
>>> trapped_water([3, 0, 3])
3
>>> largest_banner([2, 1, 5, 6, 2, 3])
10
>>> largest_banner([4])
4
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 35` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

trapped_water is "best on the left" and "best on the right": two passes with running
maxima (like ex 04), then combine. largest_banner uses the stack of ex 30/31 in a
smart way and the sliding-boundaries idea of ex 11.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `new_list(n, val)` (exercise 12): A new list of n elements, all equal to val.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

trapped_water: for a single tower i, what two numbers do you need? Compute them for all
towers of the example on paper. Do you need a table of size n for each, or can ONE of them
become a running variable?
largest_banner: for the tower of height 5 in the example, how far can a banner of height 5
extend to the left and to the right? Which towers stop it?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  trapped_water_one_pass(H): the water in O(1) extra memory, with two indexes
(left and right) moving toward each other and two running maxima.

---

```bash
python algo.py test 35      # run the tests
python algo.py hint 35      # a tip (one at a time, 3 in total)
python algo.py debrief 35   # unlocked when the tests pass
```
