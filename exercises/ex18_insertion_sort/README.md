# Exercise 18 — Sorting a hand of cards

_Chapter 5 · The Sorting Guild_ &nbsp;|&nbsp; code to write: [`ex18_insertion_sort.py`](ex18_insertion_sort.py)

## 📖 Story

Ada deals you cards, one by one. You keep your hand sorted: each new card slides
in at the right place, pushing the bigger cards one step to the right. That is
all it takes to sort anything.

## 🎯 Mission

```text
Write, all IN PLACE (the list is modified, nothing is returned):

  insert_sorted(L, x)     L is sorted in increasing order. Insert x so that L stays
                          sorted. You may only use append, reading and writing
                          cells (no insert method!).
  insertion_sort(L)       sort L in increasing order using insert_sorted's idea.
                          Hint: the sorted hand is the beginning of the list.
                          (You may write it with your own loops; swap from ex 06 is available.)
```

## 🧪 Examples

```text
>>> L = [1, 4, 8, 9]
>>> insert_sorted(L, 5)
>>> L
[1, 4, 5, 8, 9]
>>> L = [5, 2, 9, 1, 5, 6]
>>> insertion_sort(L)
>>> L
[1, 2, 5, 5, 6, 9]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 18` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

swap (ex 06) is the brick of every in-place algorithm. is_sorted (ex 05) is the
property you finally ENFORCE instead of just checking. And "shift the big ones to
the right" is the reverse of what rotate_left did in ex 06.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `swap(L, i, j)` (exercise 06): Exchange L[i] and L[j], in place. Returns nothing.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Sort [4, 3, 1, 2] with cards on the table, one move at a time, and count the
moves. Then do it again on [1, 2, 3, 4]. Which input is the best case, which is
the worst? Predict the number of comparisons before you code.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  insertion_sort_count(L): sort L like insertion_sort and RETURN the number
of times an element was moved to the right (the "inversions" of the list).

---

```bash
python algo.py test 18      # run the tests
python algo.py hint 18      # a tip (one at a time, 3 in total)
python algo.py debrief 18   # unlocked when the tests pass
```
