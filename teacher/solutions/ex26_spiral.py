import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

new_matrix = previous(24, "new_matrix")


def spiral_positions(rows, cols):
    result = []
    top = 0
    bottom = rows - 1
    left = 0
    right = cols - 1
    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            result.append((top, j))
        for i in range(top + 1, bottom + 1):
            result.append((i, right))
        if top < bottom:
            for j in range(right - 1, left - 1, -1):
                result.append((bottom, j))
        if left < right:
            for i in range(bottom - 1, top, -1):
                result.append((i, left))
        top = top + 1
        bottom = bottom - 1
        left = left + 1
        right = right - 1
    return result


def spiral_order(M):
    result = []
    P = spiral_positions(len(M), len(M[0]))
    for k in range(len(P)):
        (i, j) = P[k]
        result.append(M[i][j])
    return result


def spiral_matrix(rows, cols):
    M = new_matrix(rows, cols, 0)
    P = spiral_positions(rows, cols)
    for k in range(len(P)):
        (i, j) = P[k]
        M[i][j] = k + 1
    return M


def ring_sum(M, k):
    n = len(M)
    lo = k
    hi = n - 1 - k
    if lo > hi:
        return 0
    if lo == hi:
        return M[lo][lo]
    total = 0
    for j in range(lo, hi + 1):
        total = total + M[lo][j] + M[hi][j]
    for i in range(lo + 1, hi):
        total = total + M[i][lo] + M[i][hi]
    return total
