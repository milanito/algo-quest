# Exercise 32 — The shopping trip

_Chapter 8 · The Forbidden Wing_ &nbsp;|&nbsp; code to write: [`ex32_shopping.py`](ex32_shopping.py)

## 📖 Story

The Library cashier is a robot with a fixed rule: customers put books on the belt;
the robot scans them in order and as soon as a customer cannot pay, it STOPS and
refuses everything after. Can you work out who gets served?

## 🎯 Mission

```text
The belt is a list of prices (positive integers, at most 10000) in the order the books were put on it.
The customer's budget is a positive integer.

  bought(prices, budget)      how many books are bought: the books are taken IN ORDER and
                              the robot stops at the first book that does not fit in the
                              REMAINING budget (it does not try later, cheaper books).
  money_left(prices, budget)  the money left at the end of that process.
  max_books(prices, budget)   now the customer may CHOOSE any books: the largest number of
                              books that fit in the budget altogether. (Think: which
                              books would you pick? No sort function is available, but
                              counting_sort(L, size) from ex 14 is yours: it sorts values in [0, size-1],
                              so size must be the biggest price + 1.)
  cheapest_basket(prices, k)  the smallest total price of k different books of the list
                              (k <= len(prices)).
```

## 🧪 Examples

```text
>>> bought([5, 3, 8, 2, 1], 12)       # 5 + 3 = 8; the 8 does not fit (4 left) -> stop
2
>>> money_left([5, 3, 8, 2, 1], 12)
4
>>> max_books([5, 3, 8, 2, 1], 12)    # 1 + 2 + 3 + 5 = 11
4
>>> cheapest_basket([5, 3, 8, 2, 1], 3)
6
```

## 📏 Rules

- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception("...")`, `print`, `ord`, `chr`, `abs`.
- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,
  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,
  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.
  The point is the **algorithm**, not Python tricks.
  `python algo.py test 32` warns you if you drift away from the toolbox (it never blocks you).

## 🔗 Link with what you already built

`bought` is the simple linear loop with an early exit (ex 02). max_books and
cheapest_basket are the same idea after sorting (ex 14, 22 or 23): GREEDY — always
take the cheapest next. You'll see that the order of the data changes the algorithm.

**Functions borrowed from earlier exercises** (the file imports them for you; if yours does not pass yet, the reference version is lent to you):

- `counting_sort(L, size)` (exercise 14): New sorted list. Values of L are in [0, size - 1].

## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard

Prove to your group why taking the CHEAPEST books first maximises the number of
books (exchange argument: if an optimal basket contains an expensive book while a
cheaper one is not chosen, what happens if you swap them?). Then: could the same
strategy work if you wanted to maximise the TOTAL VALUE of the books instead?

## 🎒 Solo corner — on your own, at home, after the debrief

BONUS  best_value_3(prices, values, budget): each book has a price and a value. Return the
best total value among baskets of at most 3 books whose prices fit in the budget. Show with a
small example that "cheapest first" can be wrong for the maximal total value.

---

```bash
python algo.py test 32      # run the tests
python algo.py hint 32      # a tip (one at a time, 3 in total)
python algo.py debrief 32   # unlocked when the tests pass
```
