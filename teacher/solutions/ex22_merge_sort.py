import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

merge = previous(21, "merge")


def extract(L, start, end):
    result = []
    for i in range(start, end):
        result.append(L[i])
    return result


def merge_sort(L):
    if len(L) <= 1:
        return extract(L, 0, len(L))
    mid = len(L) // 2
    left = merge_sort(extract(L, 0, mid))
    right = merge_sort(extract(L, mid, len(L)))
    return merge(left, right)


def _sort_count(L):
    if len(L) <= 1:
        return (extract(L, 0, len(L)), 0)
    mid = len(L) // 2
    (left, cl) = _sort_count(extract(L, 0, mid))
    (right, cr) = _sort_count(extract(L, mid, len(L)))
    result = []
    i = 0
    j = 0
    inv = cl + cr
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1
            inv = inv + len(left) - i
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1
    return (result, inv)


def count_inversions(L):
    (_, inv) = _sort_count(L)
    return inv
