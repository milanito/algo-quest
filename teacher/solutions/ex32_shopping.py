import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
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
