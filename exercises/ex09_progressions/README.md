# Exercise 09 — Rules of the sequence

_Chapter 2 · The Pattern Hall_ &nbsp;|&nbsp; code to write: [`ex09_progressions.py`](ex09_progressions.py)

## 📖 Story

In the Pattern Hall, two curators argue. One claims that the numbers on the
spines of a collection grow by a constant step. The other says each number is the
sum of the two before it. "Settle it", says Ada, "with code."

## 🎯 Mission

```text
Two checks on a list of integers (the list is never modified):

  arithmetic(L)    L has at least 2 elements and each one is obtained by adding
                   the same constant to the previous one (the "ratio", or step).
                   If the ratio is NOT zero, return it. In every other case
                   (ratio 0, not arithmetic, fewer than 2 elements) return 0.

  check_lucas(L)   True if every element, starting from the third one, is the SUM
                   OF THE TWO PREVIOUS ones. The first two values are free.
                   [] , [x] and [x, y] are valid.

Both must stop as soon as the answer is known.
```

## 🧪 Examples

```text
>>> arithmetic([1, 2, 3, 4, 5, 6, 7])
1
>>> arithmetic([5, 8, 11, 14, 17])
3
>>> arithmetic([10, 7, 4])
-3
>>> arithmetic([1, 1, 1, 1, 1])
0
>>> arithmetic([12])
0
>>> check_lucas([0, 1, 1, 2, 3, 5, 8])
True
>>> check_lucas([-2, -1, -3, -4, -7])
True
>>> check_lucas([-2, -1, 0, 1, 2])
False
>>> check_lucas([])
True
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 9` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

Same skeleton as is_sorted (ex 05): a rule that must hold for every neighbour
(or pair of neighbours). The twist: the rule is no longer "L[i] <= L[i+1]" but
a relation that uses a REFERENCE value (the ratio) or TWO previous cells.
check_lucas will meet Fibonacci again right here (bonus)!



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

For `arithmetic`: what is the ratio? When can you compute it? Is the answer 0
"no progression" or "progression of ratio 0"? Decide how the SAME return value
can be used for both, and discuss why the exam wants it that way.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  fibonacci_list(n): the first n terms of the Fibonacci sequence
0, 1, 1, 2, 3, 5, 8, ... ([] for n = 0, [0] for n = 1). Build it with a loop and
append. check_lucas must accept the result!

---

```bash
python algo.py test 9      # run the tests
python algo.py hint 9      # a tip (one at a time, 3 in total)
python algo.py debrief 9   # unlocked when the tests pass
```
