# Exercise 31 — The mysterious container

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex31_stack_or_queue.py`](ex31_stack_or_queue.py)

## 📖 Story

Ada found a black box in the Forbidden Wing. Things go in, things come out, but she
has lost the manual. Is it a STACK (last in, first out), a QUEUE (first in, first
out), neither... or both? Only the log of its operations survives.

## 🎯 Mission

```text
The log is a list of operations. Each operation is a tuple:
   ("in", v)    the value v goes into the box
   ("out", v)   the value v comes out of the box
Initially the box is empty. All the values that go in are DIFFERENT, and every "out"
returns a value that is currently in the box.

  simulate_stack(log)    simulate a STACK (the value that comes out is the LAST one put in
                         that is still inside). Return True if every ("out", v) of the log
                         is consistent with this behaviour, False otherwise.
  simulate_queue(log)    the same for a QUEUE (the FIRST one put in that is still inside).
  classify(log)          one of the strings "stack", "queue", "both", "neither" for the
                         behaviour compatible with the log.
  (empty-box rule: a log is invalid if an "out" happens when nothing was inside; you can
   assume that never happens.)
```

## 🧪 Examples

```text
>>> classify([("in", 1), ("in", 2), ("out", 2), ("out", 1)])
'stack'
>>> classify([("in", 1), ("in", 2), ("out", 1), ("out", 2)])
'queue'
>>> classify([("in", 1), ("out", 1), ("in", 2), ("out", 2)])
'both'
>>> classify([("in", 1), ("in", 2), ("in", 3), ("out", 2), ("out", 1), ("out", 3)])
'neither'
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 31` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

In ex 30 you USED a stack (append / pop) and a queue (index + advance). Now you
IMPLEMENT their behaviour yourself and compare it to a log. You also practise
reading a specification with tuples: the same tuples (a, b) you already use for
positions.



## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

This is an exam-style question: "write an algorithm that tells whether a
box behaves like a stack, a queue, or both". On paper, which logs are compatible with
BOTH? Is there a log compatible with a queue but NOT with a stack? Find all the logs
of length 4 that give "both". Then split: one person codes the stack check, one the
queue check, then merge into classify.

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  min_on_top(log): while simulating a stack, return the smallest value that was
EVER on top of the stack after an operation (None if the stack is never non-empty). Don't scan the
stack to find the minimum at each step.

---

```bash
python algo.py test 31      # run the tests
python algo.py hint 31      # a tip (one at a time, 3 in total)
python algo.py debrief 31   # unlocked when the tests pass
```
