import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def counting_sort(L, size):
    H = histogram(L, size)
    result = []
    for v in range(size):
        for _ in range(H[v]):
            result.append(v)
    return result


def sort_naturals(L):
    if len(L) == 0:
        return []
    (imin, imax) = min_max_positions(L)
    return counting_sort(L, L[imax] + 1)


def sort_integers(L):
    if len(L) == 0:
        return []
    (imin, imax) = min_max_positions(L)
    low = L[imin]
    shifted = []
    for i in range(len(L)):
        shifted.append(L[i] - low)
    result = counting_sort(shifted, L[imax] - low + 1)
    for i in range(len(result)):
        result[i] = result[i] + low
    return result
