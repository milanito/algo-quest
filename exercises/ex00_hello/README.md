# Exercise 00 — Hello, Archivist

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex00_hello.py`](ex00_hello.py)

## 📖 Story

The Great Library of Algoria was hit by a storm last night: books on the floor,
shelves upside down, catalogues scrambled. Ada, the Head Librarian, hands you a
lantern. "You're my new apprentice. Before anything else, let's check that
your tools work."

## 🎯 Mission

```text
This first exercise teaches the ROUTINE you will repeat for every quest:

   1. Read the mission (you're doing it right now).
   2. Write your code in this file, where it says  ✏️ YOUR CODE.
   3. Run   python algo.py test 0   and read what it tells you.
   4. Stuck?   python algo.py hint 0      Passed?   python algo.py debrief 0

Now write two functions (plus a bonus one for your Solo Corner):

   shelf_size(shelf)   returns the number of books on the shelf
                       (a shelf is a Python list, e.g. [12, 7, 7, 30]).
   welcome(name)       returns the text  "Welcome to the Library, <name>!"
                       (name is a string, e.g. "Ada").
```

## 🧪 Examples

```text
>>> shelf_size([12, 7, 7, 30])
4
>>> shelf_size([])
0
>>> welcome("Ada")
'Welcome to the Library, Ada!'
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 0` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

This is the first brick, so there is nothing to reuse yet. But keep an eye open:
from exercise 02 on, you will see lines like   count = previous(1, "count")
They mean "use MY function `count` from exercise 01". If yours already passes
its tests, YOUR code is used. If not, the Library lends you a reference copy
so that you are never blocked. Your work builds up, exercise after exercise.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Each of you says out loud, in one sentence: "a function is ...". Compare. Then
decide who is the DRIVER (types) for this exercise: the driver changes at each
exercise (see GROUP_GUIDE.md for the 4 roles).

## 🎒 Solo corner — on your own, at home, after the debrief

Bonus function below: welcome_all(names) -> a NEW list with one welcome message
per name (use your own welcome!). It is your first list-building loop.

---

```bash
python algo.py test 0      # run the tests
python algo.py hint 0      # a tip (one at a time, 3 in total)
python algo.py debrief 0   # unlocked when the tests pass
```
