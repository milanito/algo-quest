# Exercise 19 — The lazy mover

_Chapter 5 · The Sorting Guild_ &nbsp;|&nbsp; code to write: [`ex19_selection_sort.py`](ex19_selection_sort.py)

## 📖 Story

Moving books is tiring for Ada's old back. "Find the right book first, THEN move
it. Each book must travel at most once." Can you sort a shelf with the fewest
possible moves?

## 🎯 Mission

```text
Write, IN PLACE (return nothing):

  index_of_min(L, start)    the index of the smallest value of L[start..end]
                            (the first one on a tie). start < len(L).
  selection_sort(L)         for each position i from the left, put the smallest of
                            the remaining elements there, using ONE swap per
                            position at most. No more than len(L) - 1 swaps. Always scan the whole rest of
                            the list to look for the minimum (n(n-1)/2 comparisons, even
                            if the list is already sorted: that is the cost profile of
                            this algorithm).
```

## 🧪 Examples

```text
>>> index_of_min([5, 3, 8, 3], 1)
1
>>> L = [5, 2, 9, 1, 5, 6]
>>> selection_sort(L)
>>> L
[1, 2, 5, 5, 6, 9]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 19` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

index_of_min is min_max_positions (ex 04) limited to a part of the list. swap
(ex 06) is again your tool. And you can compare with insertion sort (ex 18): same
result, a very different cost profile.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `swap(L, i, j)` (exercise 06): Exchange L[i] and L[j], in place. Returns nothing.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Sort [3, 1, 2, 4] by hand with each algorithm (insertion vs selection). Count
comparisons AND moves. In which situation is selection sort the better choice?
One person defends each algorithm for 1 minute.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  selection_sort_max(L): the "mirror" version that builds the sorted part from
the RIGHT by moving the biggest element to the end at each step.

---

```bash
python algo.py test 19      # run the tests
python algo.py hint 19      # a tip (one at a time, 3 in total)
python algo.py debrief 19   # unlocked when the tests pass
```
