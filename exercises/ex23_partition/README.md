# Exercise 23 — Left of the line, right of the line

_Chapter 6 · The Fast Corridor_ &nbsp;|&nbsp; code to write: [`ex23_partition.py`](ex23_partition.py)

## 📖 Story

Ada draws a chalk line on the floor with one special book, the PIVOT. "Everyone
smaller than the pivot goes to the left of the line, everyone bigger to the
right. Don't use any extra room: shuffle the books where they stand."

## 🎯 Mission

```text
Write, IN PLACE:

  partition(L, pivot_value)   rearrange L so that all the elements < pivot_value come
                              first, then those == pivot_value, then those > pivot_value
                              (the Dutch flag problem: three zones).
                              Return the pair (i, j): L[0..i-1] < pivot, L[i..j-1] ==
                              pivot, L[j..end] > pivot. ONE pass, no new list.
  quick_sort(L)               sort L in place: choose the middle element's value as pivot,
                              partition, then sort the left zone and the right zone
                              recursively. Returns None.
                              (quick_sort needs a helper that works on a RANGE [lo, hi[ of the list: write a
                              second partition function with extra parameters lo and hi.
                              Use the 3 zones: a 2-zone partition recurses too deep when
                              many values are equal.)
```

## 🧪 Examples

```text
>>> L = [5, 1, 5, 9, 2, 5, 7]
>>> partition(L, 5)
(2, 5)
>>> L          # one possible result
[1, 2, 5, 5, 5, 9, 7]
>>> L = [5, 2, 9, 1, 5, 6]
>>> quick_sort(L)
>>> L
[1, 2, 5, 5, 6, 9]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 23` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

swap (ex 06) does the moving. The "three zones" idea extends the histogram (ex 12)
with positions. And quick_sort is merge_sort's cousin: instead of splitting
blindly and merging carefully, it splits carefully and needs no merge.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `swap(L, i, j)` (exercise 06): Exchange L[i] and L[j], in place. Returns nothing.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Draw the list as three coloured zones (smaller / equal / bigger) plus a fourth
"not yet looked at" zone. At each step you inspect the first not-yet-looked cell:
what do you do for each of the 3 cases? Where are the boundaries after each case?
Four people, four borders: act it out.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  kth_smallest(L, k): the k-th smallest element (k = 0 is the minimum) WITHOUT
fully sorting: partition, then continue only in the zone that contains position k
(quickselect). L may be modified.

---

```bash
python algo.py test 23      # run the tests
python algo.py hint 23      # a tip (one at a time, 3 in total)
python algo.py debrief 23   # unlocked when the tests pass
```
