# Exercise 29 — The living library

_Chapter 7 · The Map Room_ &nbsp;|&nbsp; code to write: [`ex29_life.py`](ex29_life.py)

## 📖 Story

At night, the books of the Map Room come alive. Each shelf holds a living book (1)
or a dead one (0). At dawn all shelves update AT THE SAME TIME, following three
simple laws. Will the library flourish... or fall silent?

## 🎯 Mission

```text
G is a rectangular grid of 0 (dead) and 1 (alive). The cells outside the grid are
considered DEAD. One generation transforms G into a new grid N:

  • a living cell with 2 or 3 living neighbours stays alive,
  • a living cell with any other number of neighbours dies,
  • a dead cell with EXACTLY 3 living neighbours becomes alive.

Write (reuse count_neighbours from ex 27 and new_matrix from ex 24):

  next_generation(G)         the NEW grid after one generation. G is not modified!
  evolve(G, n)               the grid after n generations (n >= 0).
  population(G)              the number of living cells.
  is_stable(G)               True if next_generation(G) gives back exactly G (compare the cells with loops).
```

## 🧪 Examples

```text
>>> blinker = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
>>> next_generation(blinker)
[[0, 1, 0], [0, 1, 0], [0, 1, 0]]
>>> evolve(blinker, 2)
[[0, 0, 0], [1, 1, 1], [0, 0, 0]]
>>> population(blinker)
3
>>> is_stable([[1, 1], [1, 1]])
True
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 29` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

count_neighbours (ex 27) is the whole difficulty: if you wrote it well, the rest is
easy. The new difficulty is "simultaneous update": you must NOT modify the grid while
you are still reading it. new_matrix (ex 24) gives you the second grid.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `count_neighbours(G, i, j)` (exercise 27): Number of 1 among the (up to 8) neighbours of (i, j).
- `new_matrix(rows, cols, val)` (exercise 24): A rows x cols matrix filled with val, every row a different list.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Take a 3x3 sheet and play a few generations by hand on the blinker and on the block
(2x2 full). Why does updating the cells ONE BY ONE in the same grid give a
wrong result? Find an example with two neighbouring cells where it matters.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  period(G, limit): the smallest p in [1, limit] where evolve(G, p) gives back exactly G (compare cell by cell!), or 0 if
none. (The blinker has period 2, the block period 1.)

---

```bash
python algo.py test 29      # run the tests
python algo.py hint 29      # a tip (one at a time, 3 in total)
python algo.py debrief 29   # unlocked when the tests pass
```
