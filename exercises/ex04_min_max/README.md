# Exercise 04 — Oldest and newest

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex04_min_max.py`](ex04_min_max.py)

## 📖 Story

Ada wants a plaque in the entrance hall: "Oldest book" and "Newest book". The
shelf holds publication years (a list of integers). You don't know the values in
advance — you have to FIND them, and report where they sit.

## 🎯 Mission

```text
Write  min_max_positions(L)  which returns a pair (pos_min, pos_max):
the positions of the smallest value and of the biggest value of the list L.

  • When several elements share the minimum (or the maximum), return the
    position of the FIRST one.
  • If L is empty, raise an exception:   raise Exception("empty list")
  • L must not be modified. Go through the list only ONCE.
```

## 🧪 Examples

```text
>>> min_max_positions([1, 8, -2, 9, 12, -5, 0, 25, 12])
(5, 7)
>>> min_max_positions([8, 5, 8, 5, 8])
(1, 0)
>>> min_max_positions([4])
(0, 0)
>>> min_max_positions([])
Exception: empty list
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 4` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Exercises 01-03 looked for a KNOWN value. Here we look for an UNKNOWN one:
the best candidate so far is remembered (by its position!) and challenged by
every new element. You will call min_max_positions many times later:
hailstones (ex 16) and counting sort (ex 14); the same "remember the best candidate" idea returns in selection sort (ex 19).



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Everyone: how do you find the tallest person in a classroom without measuring
everybody twice? Describe the procedure in 3 steps, then say what the "champion
so far" is at the very beginning (before looking at anybody).

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  value_range(L): the difference (max - min) of the values of L, computed
with your min_max_positions. Raise the same exception for [].

---

```bash
python algo.py test 4      # run the tests
python algo.py hint 4      # a tip (one at a time, 3 in total)
python algo.py debrief 4   # unlocked when the tests pass
```
