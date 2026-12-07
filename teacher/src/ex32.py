ID = 32
SLUG = "shopping"
TITLE = "The shopping trip"
CHAPTER = 8

STORY = r'''
The Library cashier is a robot with a fixed rule: customers put books on the belt;
the robot scans them in order and as soon as a customer cannot pay, it STOPS and
refuses everything after. Can you work out who gets served?
'''

MISSION = r'''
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
'''

EXAMPLES = r'''
>>> bought([5, 3, 8, 2, 1], 12)       # 5 + 3 = 8; the 8 does not fit (4 left) -> stop
2
>>> money_left([5, 3, 8, 2, 1], 12)
4
>>> max_books([5, 3, 8, 2, 1], 12)    # 1 + 2 + 3 + 5 = 11
4
>>> cheapest_basket([5, 3, 8, 2, 1], 3)
6
'''

LINK = r'''
`bought` is the simple linear loop with an early exit (ex 02). max_books and
cheapest_basket are the same idea after sorting (ex 14, 22 or 23): GREEDY — always
take the cheapest next. You'll see that the order of the data changes the algorithm.
'''

TEAM = r'''
Prove to your group why taking the CHEAPEST books first maximises the number of
books (exchange argument: if an optimal basket contains an expensive book while a
cheaper one is not chosen, what happens if you swap them?). Then: could the same
strategy work if you wanted to maximise the TOTAL VALUE of the books instead?
'''

SOLO = r'''
BONUS  best_value_3(prices, values, budget): each book has a price and a value. Return the
best total value among baskets of at most 3 books whose prices fit in the budget. Show with a
small example that "cheapest first" can be wrong for the maximal total value.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your counting_sort from exercise 14 (values must be small integers)
counting_sort = previous(14, "counting_sort")


def bought(prices, budget):
    """Number of books bought in order; stop at the first one that does not fit."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def money_left(prices, budget):
    """Money left after the in-order process of `bought`."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def max_books(prices, budget):
    """Largest number of books whose prices sum to at most budget."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def cheapest_basket(prices, k):
    """Smallest total price of k books."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def best_value_3(prices, values, budget):
    """BONUS: best total value of a basket of at most 3 books within the budget."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

counting_sort = previous(14, "counting_sort")


def bought(prices, budget):
    i = 0
    while i < len(prices) and prices[i] <= budget:
        budget = budget - prices[i]
        i = i + 1
    return i


def money_left(prices, budget):
    i = 0
    while i < len(prices) and prices[i] <= budget:
        budget = budget - prices[i]
        i = i + 1
    return budget


def _sorted_prices(prices):
    biggest = 0
    for i in range(len(prices)):
        if prices[i] > biggest:
            biggest = prices[i]
    return counting_sort(prices, biggest + 1)


def max_books(prices, budget):
    S = _sorted_prices(prices)
    return bought(S, budget)


def cheapest_basket(prices, k):
    S = _sorted_prices(prices)
    total = 0
    for i in range(k):
        total = total + S[i]
    return total


def best_value_3(prices, values, budget):
    best = 0
    n = len(prices)
    for a in range(n):
        if prices[a] <= budget and values[a] > best:
            best = values[a]
        for b in range(a + 1, n):
            if prices[a] + prices[b] <= budget and values[a] + values[b] > best:
                best = values[a] + values[b]
            for c in range(b + 1, n):
                if prices[a] + prices[b] + prices[c] <= budget and values[a] + values[b] + values[c] > best:
                    best = values[a] + values[b] + values[c]
    return best
'''

TESTS = r'''
import random

bought = fn(EX, "bought")
money_left = fn(EX, "money_left")
max_books = fn(EX, "max_books")
cheapest_basket = fn(EX, "cheapest_basket")
best_value_3 = fn(EX, "best_value_3")


def test_bought_examples():
    eq(bought([5, 3, 8, 2, 1], 12), 2)
    eq(bought([1, 1, 1], 10), 3)
    eq(bought([20, 1], 10), 0)
    eq(bought([], 10), 0)
    eq(bought([5, 5], 10), 2)


def test_bought_stops_at_first_failure():
    # the cheap last book would fit, but the robot has already stopped
    eq(bought([5, 9, 1], 10), 1)


def test_bought_reads_only_what_it_needs():
    L = Spy([3, 100] + [1] * 5000)
    eq(bought(L, 10), 1)
    fits(L.reads, 10, "list elements read")


def test_money_left():
    eq(money_left([5, 3, 8, 2, 1], 12), 4)
    eq(money_left([], 7), 7)
    eq(money_left([5, 5], 10), 0)
    eq(money_left([20], 10), 10)


def test_max_books():
    eq(max_books([5, 3, 8, 2, 1], 12), 4)
    eq(max_books([5, 5, 5], 4), 0)
    eq(max_books([], 10), 0)
    eq(max_books([1, 1, 1], 3), 3)
    eq(max_books([10, 1, 9, 2, 8, 3], 14), 4)


def test_max_books_random():
    rnd = random.Random(32)
    for _ in range(60):
        P = [rnd.randint(1, 20) for _ in range(rnd.randint(0, 10))]
        B = rnd.randint(1, 60)
        s, n, t = sorted(P), 0, 0
        for p in s:
            if t + p <= B:
                t += p
                n += 1
            else:
                break
        eq(max_books(list(P), B), n)


def test_max_books_keeps_input():
    P = [5, 3, 8]
    max_books(P, 9)
    unchanged([5, 3, 8], P)


def test_cheapest_basket():
    eq(cheapest_basket([5, 3, 8, 2, 1], 3), 6)
    eq(cheapest_basket([5, 3, 8, 2, 1], 0), 0)
    eq(cheapest_basket([5, 3, 8, 2, 1], 5), 19)
    eq(cheapest_basket([4], 1), 4)


def test_big_lists_are_fast():
    P = [(i * 37) % 1000 + 1 for i in range(50000)]
    eq(cheapest_basket(P, 10), sum(sorted(P)[:10]))


def test_bonus_best_value_3():
    eq(best_value_3([5, 4, 3], [10, 7, 6], 8), 16)
    eq(best_value_3([5, 4, 3], [10, 7, 6], 3), 6)
    eq(best_value_3([5, 4, 3], [10, 7, 6], 1), 0)
    eq(best_value_3([1, 1, 1, 1], [1, 2, 3, 4], 3), 9)
    eq(best_value_3([1, 1, 1, 1], [4, 3, 2, 1], 3), 9)
def test_price_equal_to_the_maximum():
    eq(max_books([10000, 5], 10005), 2)
    eq(cheapest_basket([10000, 10000], 2), 20000)
    eq(max_books([10000], 10000), 1)

def test_bonus_best_value_3_exact_budget():
    P = [3, 4, 5]
    V = [10, 20, 30]
    eq(best_value_3(P, V, 3), 10)
    eq(best_value_3(P, V, 7), 30)
    eq(best_value_3(P, V, 12), 60)
    eq(best_value_3(P, V, 2), 0)

'''

HINTS = [
    r'''
    bought: a while loop with TWO conditions: there are still books AND the next book
    fits in the remaining budget. In the body: pay for the book and count it. When the
    loop stops, the counter is the answer. money_left: same loop, return the budget.
    ''',
    r'''
    max_books: if you could choose, which books would you take? The cheapest ones! Sort
    the prices (counting_sort needs a table size: the biggest price + 1; find it with a
    small loop) and apply the same in-order process: with sorted data, "stop at the first
    failure" is exactly right.
    cheapest_basket: sort, then add the k first prices.
    ''',
    r'''
    def bought(prices, budget):
        i = 0
        while i < len(prices) and prices[i] <= budget:
            budget = budget - prices[i]
            i = i + 1
        return i

    def max_books(prices, budget):
        biggest = 0
        for i in range(len(prices)):
            if prices[i] > biggest:
                biggest = prices[i]
        S = counting_sort(prices, biggest + 1)
        return bought(S, budget)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Reading a specification precisely: "stops at the first failure" is NOT the same
    as "skips the books that don't fit". bought([5, 9, 1], 10) is 1, not 2.
  • GREEDY ALGORITHMS: a locally best choice (cheapest first) that is provably globally
    optimal here. Always ask: after sorting, does a single pass solve it?
  • Reusing an earlier sorting tool as a black box and composing it with a loop.

TRICKS TO KEEP
  • Exchange argument: take an optimal solution, swap one item for a better-or-equal
    one, nothing gets worse. That is how you PROVE a greedy choice.
  • Greedy is NOT always right (the bonus: value vs price). When the objective changes,
    re-check the argument.

COMPLEXITY
  • bought: O(n). max_books: O(n + biggest price) with counting sort, O(n log n) with a
    comparison sort.
'''

TEACHER = dict(
    source="exam 'shopping' question (Info-sup) — in-order purchase with early stop",
    level=5, minutes=18,
    trains="precise reading, greedy + exchange argument, reuse of sorting",
    notes=r'''
Common wrong reading of the exam statement: continuing after a failure. The tests pin down the 'stop immediately' version.
''',
)
