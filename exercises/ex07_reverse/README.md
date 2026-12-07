# Exercise 07 — The mirror shelf

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex07_reverse.py`](ex07_reverse.py)

## 📖 Story

A cheeky ghost put the whole shelf in mirror order: the first book is last,
the last is first. Ada: "We have no room for a second shelf. Fix it right where
it stands."

## 🎯 Mission

```text
Write   reverse(L)   which reverses the list L IN PLACE (returns nothing).
No other list may be created: no append, no pop, no copy.
Use your `swap` from exercise 06 (already imported below).

For this to be the "mirror" of the exam: the element at position k must end at
position len(L) - 1 - k.
```

## 🧪 Examples

```text
>>> L = [1, 2, 3, 4, 5]
>>> reverse(L)
>>> L
[5, 4, 3, 2, 1]
>>> L = [1, 2, 3, 4]
>>> reverse(L)
>>> L
[4, 3, 2, 1]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 7` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Built directly on exercise 06: swap does the exchange, reverse decides WHICH
pairs to exchange. The exam called this function "mystère" and asked for the
in-place version (Info-sup 2018).

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `swap(L, i, j)` (exercise 06): Exchange L[i] and L[j], in place. Returns nothing.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Take 7 cards on the table (then 8). Reverse them by swapping two cards at a
time. How many swaps are necessary? What happens to the middle card when there
are 7? Is there a risk to "undo" your own work if you go too far? Decide where
to STOP before coding.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  is_palindrome(L): True if L reads the same forwards and backwards
([1, 2, 3, 2, 1] is a palindrome). Do it WITHOUT reversing anything: compare
the two ends and move towards the middle.

---

```bash
python algo.py test 7      # run the tests
python algo.py hint 7      # a tip (one at a time, 3 in total)
python algo.py debrief 7   # unlocked when the tests pass
```
