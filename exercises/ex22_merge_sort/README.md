# Exercise 22 — Divide and conquer

_Chapter 6 · The Fast Corridor_ &nbsp;|&nbsp; code to write: [`ex22_merge_sort.py`](ex22_merge_sort.py)

## 📖 Story

A mountain of 100 000 unsorted books. Ada has an idea: "Split the pile in two,
let two apprentices sort each half — and when they are done, zip the two sorted
halves with the merge you built. The apprentices use the same trick."

## 🎯 Mission

```text
Write, using your merge from exercise 21:

  extract(L, start, end)   a NEW list with the elements L[start], ..., L[end - 1]
                           (no slicing allowed! start <= end <= len(L)).
  merge_sort(L)            a NEW sorted list. Recursive: if L has 0 or 1 element it
                           is already sorted; otherwise cut it in two halves, sort
                           each half RECURSIVELY and merge. L is not modified.
                           It must handle 50 000 elements in a few seconds.
```

## 🧪 Examples

```text
>>> extract([10, 20, 30, 40, 50], 1, 4)
[20, 30, 40]
>>> merge_sort([5, 2, 9, 1, 5, 6])
[1, 2, 5, 5, 6, 9]
>>> merge_sort([])
[]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 22` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

merge (ex 21) is the engine, insertion/selection (ex 18, 19) are the slow rivals.
The tests compare the number of comparisons: you will SEE n log n beat n².

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `merge(A, B)` (exercise 21): New sorted list with all elements of the sorted lists A and B.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Draw the tree of calls for a list of 8 elements: how many levels? How many
elements are merged on each level? From this, derive the total cost without
writing any code. Then compare with the n²/2 of the previous chapter for n = 1000.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  count_inversions(L): the number of pairs (i, j) with i < j and L[i] > L[j],
in O(n log n), by counting during the merge: when an element of the RIGHT half is
taken before remaining elements of the left half, each remaining left element forms
an inversion with it. Return a number only (L unchanged).

---

```bash
python algo.py test 22      # run the tests
python algo.py hint 22      # a tip (one at a time, 3 in total)
python algo.py debrief 22   # unlocked when the tests pass
```
