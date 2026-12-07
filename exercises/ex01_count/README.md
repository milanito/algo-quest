# Exercise 01 — How many copies?

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex01_count.py`](ex01_count.py)

## 📖 Story

Ada points at a messy shelf. "The reading club wants every copy of book number
42. How many do we own? Count them — but don't move a single book."

## 🎯 Mission

```text
Write   count(x, L)   which returns how many times the value x appears in the
list L. The list L must NOT be modified.

(In the course's pseudo-code language, lists start at 1; in Python they start
at 0. The first element is L[0], the last one is L[len(L) - 1].)
```

## 🧪 Examples

```text
>>> count(7, [3, 7, 1, 7, 7])
3
>>> count(5, [3, 7, 1])
0
>>> count(5, [])
0
>>> count("a", ["a", "b", "a"])
2
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 1` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

First real brick of the chain: `count` will be reused in the very next exercise,
then again much later (binary search, sorted lists...). Write it cleanly.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Before coding: each of you proposes ONE tricky input for count (a list where a
naive code would fail). Write them down — your Skeptic checks them at the end.
Hint for the discussion: what about an empty list? all elements equal?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  count_between(lo, hi, L): how many elements e satisfy lo <= e <= hi ?
Same loop, just a different condition.

---

```bash
python algo.py test 1      # run the tests
python algo.py hint 1      # a tip (one at a time, 3 in total)
python algo.py debrief 1   # unlocked when the tests pass
```
