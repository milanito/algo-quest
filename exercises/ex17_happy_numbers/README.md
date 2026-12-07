# Exercise 17 — Caught in a loop

_Chapter 4 · The Numbers Wing_ &nbsp;|&nbsp; code to write: [`ex17_happy_numbers.py`](ex17_happy_numbers.py)

## 📖 Story

Some numbers are happy: repeat "replace the number by the sum of the squares of
its digits" and you end at 1. The others circle forever. Ada needs a detector
that knows when it is walking in circles.

## 🎯 Mission

```text
For n >= 1 let  step(n) = sum of the squares of the digits of n
(step(19) = 1*1 + 9*9 = 82).

  step(n)           as defined above. Use int_to_digits (ex 15).
  is_happy(n)       True if repeating step from n reaches 1.
                    Careful: the others loop forever, you must DETECT it.
                    Use a table of booleans (new_list from ex 12) to remember the
                    values already seen. Fact: for n < 10**9, step(n) < 1000 and
                    all later values stay under 1000, so a table of 1000 cells is enough
                    (apply step once BEFORE using the table).
  happy_below(N)    the list of happy numbers in [1, N].
```

## 🧪 Examples

```text
>>> step(19)
82
>>> is_happy(19)        # 19 -> 82 -> 68 -> 100 -> 1
True
>>> is_happy(4)         # 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4 ...
False
>>> happy_below(30)
[1, 7, 10, 13, 19, 23, 28]
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 17` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

int_to_digits (ex 15) splits numbers; new_list (ex 12) builds the "already seen"
table. The same "remember what you have visited" idea will be used for
graphs-like problems (ex 30) later on.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `int_to_digits(n)` (exercise 15): Digits of n, units first. 0 -> [0].
- `new_list(n, val)` (exercise 12): A new list of n elements, all equal to val.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Why must the sequence enter a cycle if it does not reach 1? (Think: how many
values below 1000 exist?) Which value can you stop on, 1 or any repeated value?
Explain it in one sentence to the teammate on your left.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  cycle_length(n): for a NON-happy n, the length of the cycle that the
sequence ends in (all non-happy numbers end in the same cycle, of length 8).
Return 0 for a happy number.

---

```bash
python algo.py test 17      # run the tests
python algo.py hint 17      # a tip (one at a time, 3 in total)
python algo.py debrief 17   # unlocked when the tests pass
```
