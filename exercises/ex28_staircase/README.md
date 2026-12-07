# Exercise 28 — The staircase search

_Chapter 7 · The Map Room_ &nbsp;|&nbsp; code to write: [`ex28_staircase.py`](ex28_staircase.py)

## 📖 Story

The Map Room has a special sorted archive: in every row the books grow in number
from left to right, and in every column they grow from top to bottom. Ada wants one
specific number — without visiting the whole hall.

## 🎯 Mission

```text
M is a matrix whose rows are sorted increasingly (left to right) AND whose columns are
sorted increasingly (top to bottom). Values may repeat. M has at least 1 row and 1 column. Write:

  search_rows(M, x)     True if x is in M, using binary_search (ex 20: binary_search(L, x) returns
                        True or False) on every row.
                        (The "good" solution: about rows x log2(cols) reads.)
  search_matrix(M, x)   True if x is in M, reading AT MOST rows + cols + 4 cells in total
                        (a Spy is watching your cells!). Start from a corner...
  count_less(M, x)      the number of cells of M strictly smaller than x, with at most
                        rows + cols + 4 cell reads.
```

## 🧪 Examples

```text
>>> M = [[1, 4, 7, 11],
...      [2, 5, 8, 12],
...      [3, 6, 9, 16],
...      [10, 13, 14, 17]]
>>> search_matrix(M, 5)
True
>>> search_matrix(M, 15)
False
>>> count_less(M, 8)
7
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 28` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

binary_search (ex 20) searches one sorted row. But the matrix is sorted in TWO
directions: with the right starting corner, every comparison eliminates a whole row
or a whole column. Compare the two approaches!

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `binary_search(L, x)` (exercise 20): True if x is in the sorted list L (about log2(n) reads).

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Take the top-right corner. If it is bigger than x, what can you say about its whole
column? If it is smaller than x, about its whole row? Draw the path of the search for
x = 5 and x = 15 in the example matrix. Why would the top-LEFT corner not work?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  kth_in_matrix(M, k): the k-th smallest value (k = 1 is the smallest) of such a
matrix, using binary search on the VALUE together with count_less (ex 20 technique).

---

```bash
python algo.py test 28      # run the tests
python algo.py hint 28      # a tip (one at a time, 3 in total)
python algo.py debrief 28   # unlocked when the tests pass
```
