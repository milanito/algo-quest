# Exercise 30 — Islands in the archive

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex30_islands.py`](ex30_islands.py)

## 📖 Story

Chapter 8: the Forbidden Wing. A flood has covered the Map Room: only isolated
"islands" of shelves stay dry. Ada must send a boat to each island. How many boats?
And how big is the biggest island?

## 🎯 Mission

```text
G is a rectangular grid of 0 (water) and 1 (land). Two land cells belong to the same
island if you can go from one to the other by moving UP, DOWN, LEFT or RIGHT (not
diagonally) on land cells. Write (reuse new_matrix, ex 24):

  island_size(G, i, j)   the size of the island containing the cell (i, j) (0 if (i, j) is
                         water). G must be unchanged when you return.
  count_islands(G)       the number of islands. G must be unchanged when you return.
  biggest_island(G)      the size of the largest island (0 if there is no land).

You have no recursion budget for big grids (Python stops at about 1000 nested calls):
use an explicit STACK, a list where you append and pop() the LAST element, and a
"visited" matrix.
```

## 🧪 Examples

```text
>>> G = [[1, 1, 0, 0],
...      [0, 1, 0, 1],
...      [0, 0, 0, 1],
...      [1, 0, 0, 1]]
>>> island_size(G, 0, 0)
3
>>> count_islands(G)
3
>>> biggest_island(G)
3
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 30` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Neighbours and borders (the in_grid idea of ex 27: both coordinates >= 0 and < the sizes; 4 directions now), a matrix of
booleans like the "seen" table of ex 17, and a STACK in the role the recursion would
play. The same skeleton solves mazes, paint-bucket tools and connected components.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `new_matrix(rows, cols, val)` (exercise 24): A rows x cols matrix filled with val, every row a different list.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Simulate it on paper with the 4x4 example: write the stack content after each step
while exploring the island at (0, 0). In which order are the cells visited? Does the
final answer depend on the order? Where exactly do you mark a cell as visited:
when you push it, or when you pop it? Discuss what goes wrong with the other choice.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  shortest_path(G, start, goal): the minimum number of moves between two land
cells (4 directions), or -1 if impossible (also -1 if start or goal is water;
start == goal on land gives 0). Replace the stack by a QUEUE (take the
FIRST element with an index, not pop()!): breadth-first search.

---

```bash
python algo.py test 30      # run the tests
python algo.py hint 30      # a tip (one at a time, 3 in total)
python algo.py debrief 30   # unlocked when the tests pass
```
