# Exercise 25 — The magic floor

_Chapter 7 · The Map Room_ &nbsp;|&nbsp; code to write: [`ex25_magic_square.py`](ex25_magic_square.py)

## 📖 Story

In the centre of the Map Room, a legendary floor made of square tiles: each tile
carries a number and, they say, all rows, all columns and both diagonals sum to
the same magic number. Prove the legend true — or false.

## 🎯 Mission

```text
M is a square n x n matrix of integers (n >= 1). Write:

  row_sum(M, i)       the sum of row i.
  col_sum(M, j)       the sum of column j.
  diagonals(M)        the pair (main, anti): main = M[0][0] + M[1][1] + ...,
                      anti = M[0][n-1] + M[1][n-2] + ...
  is_magic(M)         True if all the rows, all the columns and the two diagonals have
                      the SAME sum. (Do NOT require different numbers.)
  is_perfect_magic(M) True if is_magic(M) AND the cells contain exactly the numbers
                      1, 2, ..., n*n, each once. (Use a table: histogram(L, size) from ex 12 wants a FLAT list: first copy the
                      n*n cells of the matrix into one list with two nested loops. Check that every
                      value is between 1 and n*n BEFORE building the table.)
```

## 🧪 Examples

```text
>>> M = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
>>> row_sum(M, 0), col_sum(M, 0)
(15, 15)
>>> diagonals(M)
(15, 15)
>>> is_magic(M)
True
>>> is_perfect_magic([[2, 2, 2], [2, 2, 2], [2, 2, 2]])
False
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 25` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Row sums reuse the "sum" loop of the first chapters, column sums need the
transposed point of view (ex 24), and "each number once" is a histogram (ex 12).

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `histogram(L, size)` (exercise 12): H[v] = number of occurrences of v in L (0 <= v < size). One pass over L.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Before coding: how many sums must you compare for an n x n square? Is there a way to
avoid computing the same sum twice? Share: one person per direction (rows,
columns, diagonals) and agree on a function for each.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  magic_constant(n): the sum every row must have in a perfect magic square of size
n, WITHOUT building any square (add 1 + 2 + ... + n*n, then divide by n with an INTEGER division, //).

---

```bash
python algo.py test 25      # run the tests
python algo.py hint 25      # a tip (one at a time, 3 in total)
python algo.py debrief 25   # unlocked when the tests pass
```
