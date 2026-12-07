# Exercise 26 — Round and round

_Chapter 7 · The Map Room_ &nbsp;|&nbsp; code to write: [`ex26_spiral.py`](ex26_spiral.py)

## 📖 Story

A visitor wants to read every shelf of the Map Room in the most scenic order: along
the outer wall, then the next ring, and so on towards the centre. A spiral!

## 🎯 Mission

```text
M is a rectangular matrix with at least 1 row and 1 column. Write:

  spiral_order(M)       the list of all the elements read in clockwise spiral order,
                        starting at M[0][0] going right.
  spiral_matrix(rows, cols)  the rows x cols matrix containing 1, 2, 3, ... written along
                        the same clockwise spiral (it is the INVERSE operation).
  ring_sum(M, k)        the sum of the k-th ring of a SQUARE matrix (k = 0 is the
                        outer ring). Use ring borders only, never a cell twice.
```

## 🧪 Examples

```text
>>> spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
[1, 2, 3, 6, 9, 8, 7, 4, 5]
>>> spiral_order([[1, 2, 3, 4]])
[1, 2, 3, 4]
>>> spiral_matrix(3, 4)
[[1, 2, 3, 4], [10, 11, 12, 5], [9, 8, 7, 6]]
>>> ring_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1)
5
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 26` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Same matrix tools (ex 24, new_matrix), with a new twist: you walk in a pattern with
four DIRECTIONS and the boundaries shrink as you go (like the zones of partition,
ex 23, which shrank toward the middle).

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `new_matrix(rows, cols, val)` (exercise 24): A rows x cols matrix filled with val, every row a different list.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Trace the spiral on a 4x5 grid with a pencil. What are the four "boundaries" and
how does each one change after a side is finished? Divide the work: who writes the
top side, the right side, the bottom side, the left side? What special case
appears when only one row (or column) is left?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  spiral_positions(rows, cols): the list of the (row, col) pairs of a rows x cols grid in
clockwise spiral order, starting with (0, 0). Once you have it, spiral_order and spiral_matrix
become two tiny loops: refactor them to use it (one walking function, two jobs).

---

```bash
python algo.py test 26      # run the tests
python algo.py hint 26      # a tip (one at a time, 3 in total)
python algo.py debrief 26   # unlocked when the tests pass
```
