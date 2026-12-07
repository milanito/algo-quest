# Exercise 02 — Is it on the shelf?

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex02_is_present.py`](ex02_is_present.py)

## 📖 Story

A visitor asks: "Do you have book 42?" Ada sighs: "You could count the copies
like yesterday... but would you walk the WHOLE library just to answer yes or no?"

## 🎯 Mission

```text
Write two functions that both answer "is x somewhere in L?" (True / False):

  is_present_slow(x, L)   reuse your `count` from exercise 01 (already imported
                          for you below). One line.
  is_present(x, L)        the smart one: it must STOP as soon as x is found.
                          The tests spy on how many elements you read!

L must not be modified.
```

## 🧪 Examples

```text
>>> is_present(7, [3, 7, 1])
True
>>> is_present(9, [3, 7, 1])
False
>>> is_present(9, [])
False
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 2` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

`count` (exercise 01) answers a bigger question than needed: it tells HOW MANY
when we only need IF. is_present_slow reuses it; is_present beats it.
(Later, in ex 17, the same "have I already seen this?" question will detect cycles.)

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `count(x, L)` (exercise 01): Return the number of occurrences of x in L (L is not modified).

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Estimate: if the book is in the list, how many elements do you read ON AVERAGE
with the smart version? And in the worst case? And if it is absent?
Agree on three numbers (in terms of n = length of the list) before coding.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  contains_all(L, M): True if EVERY element of M is present in L.
Use your is_present. How many elements are read in the worst case?

---

```bash
python algo.py test 2      # run the tests
python algo.py hint 2      # a tip (one at a time, 3 in total)
python algo.py debrief 2   # unlocked when the tests pass
```
