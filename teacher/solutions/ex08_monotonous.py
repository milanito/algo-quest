import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

is_sorted = previous(5, "is_sorted")
reverse = previous(7, "reverse")


def monotonous_v1(L):
    if is_sorted(L):
        return True
    reverse(L)
    result = is_sorted(L)
    reverse(L)
    return result


def monotonous(L):
    increasing = True
    decreasing = True
    i = 0
    while i < len(L) - 1 and (increasing or decreasing):
        if L[i] > L[i + 1]:
            increasing = False
        if L[i] < L[i + 1]:
            decreasing = False
        i = i + 1
    return increasing or decreasing


def strictly_monotonous(L):
    increasing = True
    decreasing = True
    i = 0
    while i < len(L) - 1 and (increasing or decreasing):
        if L[i] >= L[i + 1]:
            increasing = False
        if L[i] <= L[i + 1]:
            decreasing = False
        i = i + 1
    return increasing or decreasing
