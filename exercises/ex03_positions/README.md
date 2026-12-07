# Exercise 03 — Where exactly?

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex03_positions.py`](ex03_positions.py)

## 📖 Story

"Yes, we have book 42!" Ada says proudly. The visitor frowns: "Great, but WHERE?"
Time to return an address, not just a yes. Shelf slots are numbered from 0.

## 🎯 Mission

```text
Write two functions on a list L (never modified):

  first_index(x, L)   position of the FIRST occurrence of x, or -1 if x is absent.
  last_index(x, L)    position of the LAST occurrence of x, or -1 if x is absent.
                      It must walk the list from the END and stop as soon as it
                      finds x (the tests spy on your reads).

(Also asked by the exam: always think about what -1 means: "nothing found".)
```

## 🧪 Examples

```text
>>> first_index(7, [3, 7, 1, 7])
1
>>> last_index(7, [3, 7, 1, 7])
3
>>> first_index(9, [3, 7, 1, 7])
-1
>>> last_index(9, [])
-1
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 3` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Exercise 02 said "yes or no". Exercise 03 says "where". Look: is_present(x, L)
is simply   first_index(x, L) != -1.   The same loop, a richer answer.
The same "first position where something happens" idea comes back in binary search (ex 20).



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

last_index could be written by running first_index on a reversed copy of the
list. Why is that a bad idea? (Think: memory, and cost when x sits at the end.)
Find the better idea together BEFORE coding.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  all_indexes(x, L): a NEW list with every position where x occurs,
in increasing order ([] if x is absent).

---

```bash
python algo.py test 3      # run the tests
python algo.py hint 3      # a tip (one at a time, 3 in total)
python algo.py debrief 3   # unlocked when the tests pass
```
