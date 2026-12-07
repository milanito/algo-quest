# Exercise 15 — Taking numbers apart

_Chapter 4 · The Numbers Wing_ &nbsp;|&nbsp; code to write: [`ex15_digits.py`](ex15_digits.py)

## 📖 Story

The Numbers Wing. Every book has a catalogue number, and Ada's cipher machine
needs them as separate digits. "Take them apart, put them back together, and
tell me their secrets."

## 🎯 Mission

```text
Natural numbers only (n >= 0). The digit list has the LEAST significant digit
FIRST (the units digit is at index 0). No str() and no int():
only arithmetic with // and %.

  int_to_digits(n)       the digits of n in base 10; 0 gives [0].
  digits_to_int(D)       the number whose digits are D (same order). [] gives 0.
  sum_digits(n)          the sum of the digits of n.
  is_palindrome_number(n)  True if n reads the same from both ends (121, 7, 1221).
                         Use int_to_digits and is_palindrome from ex 07.
```

## 🧪 Examples

```text
>>> int_to_digits(1204)
[4, 0, 2, 1]
>>> int_to_digits(0)
[0]
>>> digits_to_int([4, 0, 2, 1])
1204
>>> sum_digits(1204)
7
>>> is_palindrome_number(1221)
True
>>> is_palindrome_number(1231)
False
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 15` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Chapter 3 turned characters into integers. Here integers become lists of digits,
so ALL your list tools (is_palindrome from ex 07, histogram from ex 12...) work
on numbers too. Changing the representation of data is a major algorithmic trick.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `is_palindrome(L)` (exercise 07): True if L reads the same in both directions.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

What do 1204 // 10 and 1204 % 10 give? Repeat it on paper until you reach 0 and
write down all the remainders. Why do the digits come out in reverse order?
And what is the very special case that a "while n > 0" loop forgets?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  digits_in_base(n, b): same as int_to_digits but in base b (2 <= b <= 10).
digits_in_base(10, 2) is [0, 1, 0, 1] (1010 in binary, units first).

---

```bash
python algo.py test 15      # run the tests
python algo.py hint 15      # a tip (one at a time, 3 in total)
python algo.py debrief 15   # unlocked when the tests pass
```
