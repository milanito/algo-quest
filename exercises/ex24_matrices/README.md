# Exercise 24 — Grids of books

_Chapter 7 · The Map Room_ &nbsp;|&nbsp; code to write: [`ex24_matrices.py`](ex24_matrices.py)

## 📖 Story

Chapter 7: the Map Room. Algoria's archive is a grid: rows of shelves, columns of
shelves. Ada hands you a blank floor plan: "Build me any grid I ask for, and
learn to turn it around."

## 🎯 Mission

```text
A matrix is a list of rows; every row is a list of the same length. M[i][j] is the
cell on row i, column j. Write:

  new_matrix(rows, cols, val)   a NEW matrix, rows x cols, every cell equal to val.
                                Every row must be a DIFFERENT list! (use new_list)
  identity(n)                   the n x n matrix with 1 on the diagonal and 0 elsewhere.
  transpose(M)                  a NEW matrix T with T[j][i] = M[i][j]. M is a non-empty
                                rectangular matrix (at least one row and one column).
  is_symmetric(M)               True if M is square and M[i][j] == M[j][i] for all i, j.
```

## 🧪 Examples

```text
>>> new_matrix(2, 3, 0)
[[0, 0, 0], [0, 0, 0]]
>>> identity(3)
[[1, 0, 0], [0, 1, 0], [0, 0, 1]]
>>> transpose([[1, 2, 3], [4, 5, 6]])
[[1, 4], [2, 5], [3, 6]]
>>> is_symmetric([[1, 2], [2, 5]])
True
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 24` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

new_list (ex 12) builds each row; the "famous bug" announced in its debrief is
tested here. Everything in Chapter 7 uses these four tools.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `new_list(n, val)` (exercise 12): A new list of n elements, all equal to val.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Why is  M = [[0, 0, 0]] repeated 3 times (the same row object, three times) a
trap? Draw boxes and arrows for what M[0][0] = 1 modifies. Then: for a rows x cols
matrix, what are the dimensions of its transpose and how many cells move?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  rotate_right(M): a NEW matrix, M turned 90 degrees clockwise.
[[1,2,3],[4,5,6]] becomes [[4,1],[5,2],[6,3]]. Hint: transpose, then reverse every row.

---

```bash
python algo.py test 24      # run the tests
python algo.py hint 24      # a tip (one at a time, 3 in total)
python algo.py debrief 24   # unlocked when the tests pass
```
