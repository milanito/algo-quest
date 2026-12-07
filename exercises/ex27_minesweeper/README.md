# Exercise 27 — Dangerous neighbours

_Chapter 7 · The Map Room_ &nbsp;|&nbsp; code to write: [`ex27_minesweeper.py`](ex27_minesweeper.py)

## 📖 Story

Some shelves of the Map Room are cursed: touch them and the books explode.
Ada marks them with a 1 on the plan. Your job: for every other shelf, announce how
many cursed shelves touch it — sideways or diagonally.

## 🎯 Mission

```text
A grid G is a rectangular matrix of 0 (safe) and 1 (cursed). Write:

  in_grid(G, i, j)            True if (i, j) is a valid position of G
                              (works for negative or too-big values too: False!).
  count_neighbours(G, i, j)   number of 1 among the (up to 8) neighbours of (i, j)
                              (the cell (i, j) itself is NOT counted).
  minesweeper(G)              a NEW matrix N of the same size: N[i][j] = -1 if G[i][j]
                              is cursed, otherwise count_neighbours(G, i, j).
```

## 🧪 Examples

```text
>>> G = [[0, 1, 0],
...      [0, 0, 0],
...      [1, 0, 0]]
>>> count_neighbours(G, 1, 1)
2
>>> minesweeper(G)
[[1, -1, 1], [2, 2, 1], [-1, 1, 0]]
>>> in_grid(G, -1, 0)
False
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 27` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

new_matrix (ex 24) creates the result. The trick of this exercise — a SAFE test
function in_grid so you never read outside the matrix — is reused by flood fill
(ex 30) and the Game of Life (ex 29).

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `new_matrix(rows, cols, val)` (exercise 24): A rows x cols matrix filled with val, every row a different list.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

List the 8 "direction" pairs (di, dj) on paper. Can you enumerate them with two
nested loops instead of writing eight if statements? What value of (di, dj) must be
skipped? Compare your solutions in the group.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  count_isolated(G): number of cursed cells whose neighbours are ALL safe
(isolated mines). Use count_neighbours.

---

```bash
python algo.py test 27      # run the tests
python algo.py hint 27      # a tip (one at a time, 3 in total)
python algo.py debrief 27   # unlocked when the tests pass
```
