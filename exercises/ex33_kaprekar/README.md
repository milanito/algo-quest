# Exercise 33 — The magic constant 6174

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex33_kaprekar.py`](ex33_kaprekar.py)

## 📖 Story

In the Forbidden Wing a mathematician left a riddle on a wall: "Take any four-digit
number. Arrange its digits to make the biggest and the smallest number you can.
Subtract. Repeat. You will always end at the same place." Ada wants you to prove it —
for all 10 000 numbers.

## 🎯 Mission

```text
A number n between 0 and 9999 is written with EXACTLY 4 digits (pad with zeros on the
left: 7 is 0007). If the four digits are all equal (0000, 1111, ..., 9999) the number is
FORBIDDEN: raise Exception("repdigit").

  kaprekar_step(n)       biggest arrangement of the digits of n minus smallest arrangement
                         (the smallest one may start with zeros: 0378). Use the digit tools
                         of ex 15 and counting_sort (ex 14).
  kaprekar_sequence(n)   the list n, step(n), step(step(n)), ... stopped as soon as a value
                         EQUALS the previous one (that final repeated value is included
                         once more, so the list ends with two identical numbers).
  kaprekar_steps(n)      how many steps are needed to reach 6174 (0 for 6174 itself).
  hardest_kaprekar()     the largest number of steps over ALL allowed n in [0, 9999].
```

## 🧪 Examples

```text
>>> kaprekar_step(3524)         # 5432 - 2345
3087
>>> kaprekar_sequence(3524)
[3524, 3087, 8352, 6174, 6174]
>>> kaprekar_steps(3524)
3
>>> kaprekar_steps(6174)
0
>>> kaprekar_step(1111)
Exception: repdigit
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 33` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

It chains int_to_digits and digits_to_int (ex 15), counting_sort (ex 14) and the
stopping logic of hailstone and happy numbers (ex 16, 17): a process that repeats a
function until something stabilises. This is the "fixed point" version.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `int_to_digits(n)` (exercise 15): Digits of n, units first. 0 -> [0].
- `digits_to_int(D)` (exercise 15): Number whose digits are D (units first). [] -> 0.
- `counting_sort(L, size)` (exercise 14): New sorted list. Values of L are in [0, size - 1].
- `histogram(L, size)` (exercise 12): H[v] = number of occurrences of v in L (0 <= v < size). One pass over L.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Padding! The number 0099 has digits 0, 0, 9, 9. What does int_to_digits(99) give?
How do you get four digits every time? Then: the BIGGEST arrangement is the digits in
decreasing order, and digits_to_int (units first) reads a list from the units. Which
order must the sorted list have to give the biggest number? The smallest?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  kaprekar_histogram(): a list H of length 8 where H[s] is the number of allowed n in
[0, 9999] that need exactly s steps (the histogram idea from ex 12!). Print nothing.

---

```bash
python algo.py test 33      # run the tests
python algo.py hint 33      # a tip (one at a time, 3 in total)
python algo.py debrief 33   # unlocked when the tests pass
```
