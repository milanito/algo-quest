# Exercise 20 — Guess the shelf

_Chapter 6 · The Fast Corridor_ &nbsp;|&nbsp; code to write: [`ex20_binary_search.py`](ex20_binary_search.py)

## 📖 Story

Chapter 6: the Fast Corridor. A shelf with one million sorted books. "Looking at
each book is silly", says Ada. "Open the middle one. Too big? Forget the whole
right half. Repeat." How many books will you open?

## 🎯 Mission

```text
L is SORTED in increasing order (values may repeat). Write:

  binary_search(L, x)   True if x is in L. At most about 2 x log2(n) + 4 reads of L.
  lower_bound(L, x)     the index of the FIRST element >= x (len(L) if all are < x).
                        Same cost limit. Useful to count and to insert.
  count_sorted(L, x)    how many times x appears in L, in logarithmic time,
                        using lower_bound twice (x and x + 1 for integers).
```

## 🧪 Examples

```text
>>> binary_search([1, 3, 3, 5, 8, 13], 5)
True
>>> binary_search([1, 3, 3, 5, 8, 13], 4)
False
>>> lower_bound([1, 3, 3, 5, 8, 13], 3)
1
>>> lower_bound([1, 3, 3, 5, 8, 13], 100)
6
>>> count_sorted([1, 3, 3, 3, 5], 3)
3
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 20` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Ex 02 (is_present) and ex 03 (first_index) did this in n steps on any list. When
the list is SORTED (ex 05 checks it, ex 18/19/14 produce it) you can do much better.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Play the game: one person thinks of a number between 1 and 1000, the others find
it with yes/no questions "is it bigger than ...?". What is the maximum number of
questions? Why is it related to the number of times you can halve 1000?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  integer_sqrt(n): the largest integer r with r*r <= n, found by binary search
on the VALUE r (no list!). Must work for n up to 10**12 instantly.

---

```bash
python algo.py test 20      # run the tests
python algo.py hint 20      # a tip (one at a time, 3 in total)
python algo.py debrief 20   # unlocked when the tests pass
```
