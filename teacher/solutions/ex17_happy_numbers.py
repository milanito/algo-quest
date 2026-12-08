import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

int_to_digits = previous(15, "int_to_digits")
new_list = previous(12, "new_list")


def step(n):
    D = int_to_digits(n)
    total = 0
    for i in range(len(D)):
        total = total + D[i] * D[i]
    return total


def is_happy(n):
    seen = new_list(1000, False)
    n = step(n)
    while n != 1 and not seen[n]:
        seen[n] = True
        n = step(n)
    return n == 1


def happy_below(N):
    result = []
    for n in range(1, N + 1):
        if is_happy(n):
            result.append(n)
    return result


def cycle_length(n):
    if is_happy(n):
        return 0
    n = step(n)
    seen = new_list(1000, False)
    while not seen[n]:
        seen[n] = True
        n = step(n)
    start = n
    length = 1
    n = step(n)
    while n != start:
        n = step(n)
        length = length + 1
    return length
