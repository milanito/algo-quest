import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

min_max_positions = previous(4, "min_max_positions")


def hailstone(n):
    result = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        result.append(n)
    return result


def hailstone_length(n):
    cpt = 1
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        cpt = cpt + 1
    return cpt


def hailstone_peak(n):
    S = hailstone(n)
    (imin, imax) = min_max_positions(S)
    return S[imax]


def longest_hailstone(N):
    best = 1
    best_len = 1
    for n in range(2, N + 1):
        l = hailstone_length(n)
        if l > best_len:
            best = n
            best_len = l
    return best


def steps_to_reach(n, target):
    steps = 0
    while n != target:
        if n == 1:
            return -1
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps = steps + 1
    return steps
