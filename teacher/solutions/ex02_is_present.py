import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

count = previous(1, "count")


def is_present_slow(x, L):
    return count(x, L) > 0


def is_present(x, L):
    i = 0
    while i < len(L) and L[i] != x:
        i = i + 1
    return i < len(L)


def contains_all(L, M):
    for j in range(len(M)):
        if not is_present(M[j], L):
            return False
    return True
