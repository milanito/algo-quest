import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

count = previous(1, "count")


def max_run_sum(L):
    best = L[0]
    ending_here = L[0]
    for i in range(1, len(L)):
        if ending_here > 0:
            ending_here = ending_here + L[i]
        else:
            ending_here = L[i]
        if ending_here > best:
            best = ending_here
    return best


def majority_slow(L):
    for i in range(len(L)):
        if 2 * count(L[i], L) > len(L):
            return L[i]
    return None


def majority(L):
    candidate = None
    votes = 0
    for i in range(len(L)):
        if votes == 0:
            candidate = L[i]
            votes = 1
        elif L[i] == candidate:
            votes = votes + 1
        else:
            votes = votes - 1
    cpt = 0
    for i in range(len(L)):
        if L[i] == candidate:
            cpt = cpt + 1
    if 2 * cpt > len(L):
        return candidate
    return None


def max_run_bounds(L):
    best = L[0]
    best_start = 0
    best_end = 0
    ending_here = L[0]
    start = 0
    for i in range(1, len(L)):
        if ending_here >= 0:
            ending_here = ending_here + L[i]
        else:
            ending_here = L[i]
            start = i
        if ending_here > best:
            best = ending_here
            best_start = start
            best_end = i
    return (best_start, best_end)
