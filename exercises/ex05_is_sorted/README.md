# Exercise 05 — Is the shelf in order?

_Chapter 1 · The Reading Room_ &nbsp;|&nbsp; code to write: [`ex05_is_sorted.py`](ex05_is_sorted.py)

## 📖 Story

Ada's old assistant left her this checking function before leaving. "It works",
she says, "but the library has 10 000 books and it takes forever. Can you do
better?" She hands you the old code:

## 🎯 Mission

```text
Ada's old function (written in Python for you):

      def old_check(L):
          ok = True
          i = 0
          while i < len(L) - 1:
              if L[i] > L[i + 1]:
                  ok = False
              i = i + 1
          return ok

1) What does old_check do? (Discuss it with your team first!)
2) Write   is_sorted(L)   which returns True if the elements of L are in
   increasing order (equal neighbours are fine: [1, 5, 5, 12] is sorted),
   and False otherwise. It must be FASTER than old_check: stop reading as
   soon as the answer is known. L must not be modified.
```

## 🧪 Examples

```text
>>> is_sorted([1, 5, 5, 12, 25])
True
>>> is_sorted([4, 3, 2, 1])
False
>>> is_sorted([4])
True
>>> is_sorted([])
True
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 5` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Exercise 02 stopped as soon as it FOUND something. Here you stop as soon as you
find a COUNTER-EXAMPLE. Same idea, seen from the other side. Sorted lists are
the stars of Chapter 5, so is_sorted will be handy to check your own work.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Question to settle BEFORE coding: to prove that a list is NOT sorted, how many
adjacent pairs do you need to look at, at least? And to prove that it IS sorted?
Why does this asymmetry matter for the loop you write?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  is_strictly_sorted(L): True when each element is STRICTLY smaller than
the next (so [1, 5, 5] is not strictly sorted).

---

```bash
python algo.py test 5      # run the tests
python algo.py hint 5      # a tip (one at a time, 3 in total)
python algo.py debrief 5   # unlocked when the tests pass
```
