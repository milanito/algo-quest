# Exercise 14 — Sorting without comparing

_Chapter 3 · The Counting Desk_ &nbsp;|&nbsp; code to write: [`ex14_counting_sort.py`](ex14_counting_sort.py)

## 📖 Story

A hundred thousand returned books must go back to the shelves in order of their
catalogue number — all between 0 and 99. Ada smiles: "Sorting by comparing
books two by two is slow. You already built the tool to do it much faster."

## 🎯 Mission

```text
Write (using histogram from ex 12 and min_max_positions from ex 04):

  counting_sort(L, size)   L only contains integers in [0, size - 1].
                           Return a NEW list with the same elements in increasing
                           order. L is not modified. No comparison between elements!

  sort_naturals(L)         same, but you do NOT know `size`: find the biggest value
                           first. Returns [] for an empty list.

  (bonus) sort_integers(L) same, but L may contain NEGATIVE integers too.
```

## 🧪 Examples

```text
>>> counting_sort([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10)
[0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 5, 5, 5, 9]
>>> sort_naturals([4, 100, 2, 4])
[2, 4, 4, 100]
>>> sort_naturals([])
[]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 14` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Two earlier bricks meet here: histogram (ex 12) tells how many of each value, and
counting_sort(L, size) needs size = biggest value + 1 (values in [0, size-1]).
min_max_positions (ex 04: it returns the PAIR (position of the min, position of the max)) finds the largest value so that sort_naturals can size
its table. The exam asked to read and explain this exact algorithm (Info-sup
2019 "What is it?", Info-sup 2023 "mystery") — now you build it yourself.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `histogram(L, size)` (exercise 12): H[v] = number of occurrences of v in L (0 <= v < size). One pass over L.
- `min_max_positions(L)` (exercise 04): (position of the first minimum, position of the first maximum). Raise Exception("empty list") if L is empty.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Given the histogram [2, 0, 3, 1] (two 0s, no 1, three 2s, one 3), write down on
paper the sorted list it describes. What loop structure did you use? How many
elements are written in total? Formulate the algorithm in two sentences.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS sort_integers(L) with negative numbers: shift every value by the minimum so
that everything becomes >= 0, sort, then shift back (without creating more lists than needed).

---

```bash
python algo.py test 14      # run the tests
python algo.py hint 14      # a tip (one at a time, 3 in total)
python algo.py debrief 14   # unlocked when the tests pass
```
