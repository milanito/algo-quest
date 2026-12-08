import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

merge = previous(21, "merge")


def median_slow(A, B):
    M = merge(A, B)
    if len(M) == 0:
        raise Exception("no elements")
    return (M[(len(M) - 1) // 2], M[len(M) // 2])


def kth_of_two(A, B, k):
    m = len(A)
    n = len(B)
    need = k + 1
    lo = need - n
    if lo < 0:
        lo = 0
    hi = need
    if m < hi:
        hi = m
    while lo < hi:
        i = (lo + hi) // 2
        j = need - i
        if A[i] < B[j - 1]:
            lo = i + 1
        else:
            hi = i
    i = lo
    j = need - i
    if i == 0:
        return B[j - 1]
    if j == 0:
        return A[i - 1]
    if A[i - 1] > B[j - 1]:
        return A[i - 1]
    return B[j - 1]


def median_two(A, B):
    total = len(A) + len(B)
    if total == 0:
        raise Exception("no elements")
    return (kth_of_two(A, B, (total - 1) // 2), kth_of_two(A, B, total // 2))


def percentile_two(A, B, p):
    total = len(A) + len(B)
    if total == 0:
        raise Exception("no elements")
    return kth_of_two(A, B, (total - 1) * p // 100)
