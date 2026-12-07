# Exercise 13 — The letter census

_Chapter 3 · The Counting Desk_ &nbsp;|&nbsp; code to write: [`ex13_characters.py`](ex13_characters.py)

## 📖 Story

Ada's next job: a census of LETTERS. A scribe copied a famous manuscript and
you must tell which characters appear, how often, and which one is the star of
the page. No more numbers: now it's text.

## 🎯 Mission

```text
Text contains only characters whose code is between 0 and 255. You can use
  ord(c)   the code (an integer) of a one-character string:   ord('A') == 65
  chr(i)   the character of code i:                           chr(65) == 'A'

Write (using histogram from exercise 12 — already imported):

  char_histogram(text)       a list of 256 integers: cell k contains how many
                             times the character of code k appears in text.
  distinct_chars(text)       how many DIFFERENT characters appear in text.
  most_frequent_char(text)   a pair (character, number_of_occurrences) for the
                             most frequent character. On a tie, take the
                             character with the smallest code.
                             Raise Exception("empty text") if text is empty.
```

## 🧪 Examples

```text
>>> h = char_histogram("character")
>>> h[ord('c')], h[ord('a')], h[ord('t')], h[ord('z')]
(2, 2, 1, 0)
>>> distinct_chars("character")
6
>>> most_frequent_char("character")      # a, c and r all appear twice: 'a' < 'c' < 'r'
('a', 2)
>>> most_frequent_char("hello")
('l', 2)
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 13` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Your histogram from exercise 12 (histogram(L, size) returns a list of `size` counters) does the heavy lifting (size 256 this time). To
use it you must first turn the characters into integers: a small translation step
with ord. And min_max_positions from exercise 04 would find the champion...
(min_max_positions returns the FIRST maximum, which is exactly the smallest code on a tie).

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `histogram(L, size)` (exercise 12): H[v] = number of occurrences of v in L (0 <= v < size). One pass over L.
- `min_max_positions(L)` (exercise 04): (position of the first minimum, position of the first maximum). Raise Exception("empty list") if L is empty.

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Discuss: the star character is the one with the highest counter. In which order
do you scan the 256 counters if you want the SMALLEST code on a tie? Does it
change if you use > or >= when comparing?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  is_anagram(a, b): True if the two texts contain exactly the same
characters the same number of times ("listen" / "silent"). Two histograms...
or one histogram and a smart trick: think about it.

---

```bash
python algo.py test 13      # run the tests
python algo.py hint 13      # a tip (one at a time, 3 in total)
python algo.py debrief 13   # unlocked when the tests pass
```
