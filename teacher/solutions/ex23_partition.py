import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

swap = previous(6, "swap")


def _partition_range(L, lo, hi, pivot_value):
    i = lo
    j = lo
    k = hi
    while j < k:
        if L[j] < pivot_value:
            swap(L, i, j)
            i = i + 1
            j = j + 1
        elif L[j] > pivot_value:
            k = k - 1
            swap(L, j, k)
        else:
            j = j + 1
    return (i, j)


def partition(L, pivot_value):
    return _partition_range(L, 0, len(L), pivot_value)


def _quick(L, lo, hi):
    if hi - lo <= 1:
        return
    pivot_value = L[(lo + hi) // 2]
    (i, j) = _partition_range(L, lo, hi, pivot_value)
    _quick(L, lo, i)
    _quick(L, j, hi)


def quick_sort(L):
    _quick(L, 0, len(L))


def kth_smallest(L, k):
    lo = 0
    hi = len(L)
    while True:
        pivot_value = L[(lo + hi) // 2]
        (i, j) = _partition_range(L, lo, hi, pivot_value)
        if k < i:
            hi = i
        elif k >= j:
            lo = j
        else:
            return pivot_value
