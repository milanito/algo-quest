# Exercise 10 — The hill

_Chapter 2 · The Pattern Hall_ &nbsp;|&nbsp; code to write: [`ex10_hill.py`](ex10_hill.py)

## 📖 Story

The garden of the Library is a perfect landscape: from the gate, the path
climbs steadily, then goes down steadily. A "hill". But the storm rearranged the
paths... Which of them are still hills? And where is the summit?

## 🎯 Mission

```text
A non-empty list is a HILL if it can be cut in two parts (either part may be
empty): a strictly INCREASING part followed by a strictly DECREASING part.

Write   hill(L)   which returns the summit (the highest value) if L is a hill,
and -1 otherwise. The list contains only integers >= 0. If L is empty, raise an
exception:   raise Exception("Empty list")

Examples of hills:       1 4 8 12 12 5 2  (the top can appear twice: ... 12 | 12 ...)
                         12 25 40 52      15 8 3      7      4 4
Examples of non-hills:   1 5 10 8 6 12    15 12 11 9 10 14 16    4 4 4
(So a flat PAIR such as 4 4 is a hill, but three equal values are not.)
```

## 🧪 Examples

```text
>>> hill([1, 4, 8, 12, 12, 5, 2])
12
>>> hill([12, 25, 40, 52])
52
>>> hill([15, 8, 3])
15
>>> hill([1, 5, 10, 8, 6, 12])
-1
>>> hill([15, 12, 11, 9, 10, 14, 16])
-1
>>> hill([4, 4, 4])
-1
>>> hill([])
Exception: Empty list
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 10` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Two loops one after the other: the first one walks UP while the list increases
(like is_sorted in ex 05), the second one checks that the rest goes DOWN
(is_sorted again, but reversed!). A pattern of consecutive phases.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Draw the shape of a hill on paper, mark the summit. Where does the first loop
stop? Where must the second loop START? Discuss the tricky case of a flat top
(12, 12) and of three equal numbers (4, 4, 4): exactly one of them is a hill.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  count_peaks(L): the number of positions i (not the first nor the last)
whose value is STRICTLY greater than both neighbours. [1,3,2,5,4] has 2 peaks.

---

```bash
python algo.py test 10      # run the tests
python algo.py hint 10      # a tip (one at a time, 3 in total)
python algo.py debrief 10   # unlocked when the tests pass
```
