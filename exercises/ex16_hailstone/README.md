# Exercise 16 — Hailstones

_Chapter 4 · The Numbers Wing_ &nbsp;|&nbsp; code to write: [`ex16_hailstone.py`](ex16_hailstone.py)

## 📖 Story

In the Numbers Wing, a strange rule makes numbers bounce like hailstones in a
storm: if the number is even, halve it; if it is odd, triple it and add one.
Nobody on Earth knows whether it ALWAYS ends at 1. Ada wants to watch some fall.

## 🎯 Mission

```text
For n >= 1 the hailstone sequence starts at n and repeats:
   even -> n // 2        odd -> 3 * n + 1
until it reaches 1 (the sequence includes both n and the final 1).

  hailstone(n)          the list of the whole sequence.
  hailstone_length(n)   how many numbers it contains (without building a list).
  hailstone_peak(n)     the highest value reached. Reuse min_max_positions (ex 04: it
                        returns the pair (position of the min, position of the max))
                        on the list from hailstone.
  longest_hailstone(N)  the starting number in [1, N] with the longest sequence
                        (the smallest one on a tie).
```

## 🧪 Examples

```text
>>> hailstone(6)
[6, 3, 10, 5, 16, 8, 4, 2, 1]
>>> hailstone(1)
[1]
>>> hailstone_length(7)
17
>>> hailstone_peak(7)
52
>>> longest_hailstone(10)
9
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 16` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

min_max_positions (ex 04) finds the peak. The champion-with-tie-rule pattern
(ex 13) finds the best starting number. Each function builds on the previous one.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `min_max_positions(L)` (exercise 04): (position of the first minimum, position of the first maximum). Raise Exception("empty list") if L is empty.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Predict by hand the sequence of 7. Who found the peak first? Then discuss: why
does `while n != 1` terminate for every number you tested but you cannot PROVE it
does for all? What does it mean for an algorithm to be correct without
a termination proof?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  steps_to_reach(n, target): number of steps before the sequence of n first
hits `target`, or -1 if it never does (stop as soon as you reach 1, but a target
of 1 IS reachable). Examples: steps_to_reach(6, 16) is 4, steps_to_reach(6, 6) is 0,
steps_to_reach(6, 1) is 8, steps_to_reach(6, 7) is -1.

---

```bash
python algo.py test 16      # run the tests
python algo.py hint 16      # a tip (one at a time, 3 in total)
python algo.py debrief 16   # unlocked when the tests pass
```
