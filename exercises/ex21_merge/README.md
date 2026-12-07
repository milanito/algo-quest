# Exercise 21 — Zipping two shelves

_Chapter 6 · The Fast Corridor_ &nbsp;|&nbsp; code to write: [`ex21_merge.py`](ex21_merge.py)

## 📖 Story

Two librarians each bring a perfectly sorted trolley of books. Ada asks you to
merge them into ONE sorted shelf, without ever re-sorting anything: just look at
the two front books and take the smaller.

## 🎯 Mission

```text
Write:

  merge(A, B)         A and B are sorted (increasing). Return a NEW sorted list
                      containing all elements of A and B. A and B are not modified.
                      Exactly len(A) + len(B) appends, and every element of A and
                      B is compared a limited number of times (no re-sorting!).
  merge_unique(A, B)  same, but a value present in both lists is kept
                      only ONCE in the result. A and B have no duplicates inside.
  common(A, B)        the sorted list of values present in BOTH lists
                      (A and B sorted, no duplicates inside).
```

## 🧪 Examples

```text
>>> merge([1, 4, 9], [2, 3, 10, 11])
[1, 2, 3, 4, 9, 10, 11]
>>> merge([], [5])
[5]
>>> merge_unique([1, 4, 9], [4, 5, 9])
[1, 4, 5, 9]
>>> common([1, 4, 9], [4, 5, 9])
[4, 9]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 21` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Two pointers again (ex 11), but this time one pointer per list. Your merge will be
the heart of merge sort in ex 22.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Two persons each hold a sorted list of cards and play merge face to face: who
compares what, who puts the card on the table? Write the three situations of the
loop (A empty, B empty, both alive) and discuss which loop structure handles all of them.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  merge_three(A, B, C): merge three sorted lists with at most
2 x total comparisons, using your own merge twice.

---

```bash
python algo.py test 21      # run the tests
python algo.py hint 21      # a tip (one at a time, 3 in total)
python algo.py debrief 21   # unlocked when the tests pass
```
