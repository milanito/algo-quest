# Exercise 36 — The Grand Median

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex36_grand_median.py`](ex36_grand_median.py)

## 📖 Story

The final door of the Great Library. Two ancient catalogues, each perfectly sorted,
hold billions of entries. The guardian asks one question: "What is the MEDIAN of all
the entries together?" You may not merge them: reading all the entries would take a
thousand years. Only one trick opens the door — the one you learned in the Fast
Corridor, used in a way nobody expects.

## 🎯 Mission

```text
A and B are two sorted lists (increasing, duplicates allowed, either may be empty).

  median_slow(A, B)       (lower_median, upper_median) of the union, using merge (ex 21).
                          For an odd total both are the same middle value; for an even
                          total they are the two middle values. Raise Exception("no elements")
                          if both lists are empty.
  kth_of_two(A, B, k)     the element of rank k (k = 0 is the smallest, 0 <= k < len(A) + len(B)) of the union,
                          WITHOUT building it: at most about 4 x log2(len(A) + len(B)) + 20
                          reads of A and B in total (a Spy is watching!).
  median_two(A, B)        the same pair as median_slow, using kth_of_two twice.
```

## 🧪 Examples

```text
>>> median_slow([1, 3, 5], [2, 4, 6, 8])
(4, 4)
>>> median_slow([1, 2], [3, 4])
(2, 3)
>>> kth_of_two([1, 3, 5], [2, 4, 6, 8], 0)
1
>>> kth_of_two([1, 3, 5], [2, 4, 6, 8], 6)
8
>>> median_two([1, 2], [3, 4])
(2, 3)
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 36` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Everything meets here: merge (ex 21) gives the slow solution, binary search (ex 20) gives
the logarithmic one, and the partition idea (ex 23) says "split the data so that
everything left is below everything right". You will binary search on HOW MANY elements
to take from A.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `merge(A, B)` (exercise 21): New sorted list with all elements of the sorted lists A and B.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Take k + 1 smallest elements of the union: some i of them come from A, the other j = k + 1 - i
from B. What two inequalities must hold at the border for the choice of i to be right
(A[i-1] <= B[j] and B[j-1] <= A[i])? If A[i] < B[j-1], should i be bigger or smaller?
Draw A and B as two bars with a cut each, and decide the direction of the binary search.
Take your time: this is the hardest problem of the quest.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  percentile_two(A, B, p): the element of rank (total - 1) * p // 100 of the union
(p between 0 and 100), using kth_of_two. Raise Exception("no elements") if both are empty.

---

```bash
python algo.py test 36      # run the tests
python algo.py hint 36      # a tip (one at a time, 3 in total)
python algo.py debrief 36   # unlocked when the tests pass
```
