# Exercise 12 — Pigeonholes

_Chapter 3 · The Counting Desk_ &nbsp;|&nbsp; code to write: [`ex12_histogram.py`](ex12_histogram.py)

## 📖 Story

Welcome to the Counting Desk. Readers return books and each book carries a
shelf number between 0 and 9. Ada gives you ten empty boxes: "Don't search for
each number separately. Walk through the returned books ONCE and drop a token in
the right box."

## 🎯 Mission

```text
Write three functions:

  new_list(n, val)       a NEW list of n elements, all equal to val
                         (n = 0 gives []). You will use it everywhere from now on.
  histogram(L, size)     L only contains integers between 0 and size - 1.
                         Return a list H of length `size` such that H[v] is the
                         number of times v appears in L.
                         You must read L ONLY ONCE (one loop over L, no second pass).
  (bonus) cumulative(H)  a new list C with C[i] = H[0] + H[1] + ... + H[i].
```

## 🧪 Examples

```text
>>> new_list(5, 42)
[42, 42, 42, 42, 42]
>>> new_list(0, 42)
[]
>>> histogram([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10)
[5, 3, 3, 1, 0, 3, 0, 0, 0, 1]
>>> histogram([1, 0, 1, 0, 1, 0, 1, 0, 1], 10)
[4, 5, 0, 0, 0, 0, 0, 0, 0, 0]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 12` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Chapter 2 asked yes/no questions about patterns. Chapter 3 is about COUNTING with
a table: instead of calling count(v, L) once per value v (n reads each time!), you
read L once and update a table of counters. new_list will build your tables.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

On the whiteboard, simulate histogram([2, 0, 2, 1, 2], 3) step by step: draw the
three boxes and update them one book at a time. Then answer: what is the
relationship between a value v and the position of its counter?

## 🎒 Solo corner — on your own, at home, after the debrief

Check by hand: adding all the counters of H should always give len(L). Why? Write it as a comment.
BONUS cumulative(H): prefix sums, used by the advanced sorts (counting sort in
its stable form, radix sort).

---

```bash
python algo.py test 12      # run the tests
python algo.py hint 12      # a tip (one at a time, 3 in total)
python algo.py debrief 12   # unlocked when the tests pass
```
