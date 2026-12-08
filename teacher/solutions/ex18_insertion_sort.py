import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

swap = previous(6, "swap")


def insert_sorted(L, x):
    L.append(x)
    i = len(L) - 1
    while i > 0 and L[i - 1] > x:
        L[i] = L[i - 1]
        i = i - 1
    L[i] = x


def insertion_sort(L):
    for i in range(1, len(L)):
        j = i
        while j > 0 and L[j - 1] > L[j]:
            swap(L, j - 1, j)
            j = j - 1


def insertion_sort_count(L):
    count = 0
    for i in range(1, len(L)):
        x = L[i]
        j = i
        while j > 0 and L[j - 1] > x:
            L[j] = L[j - 1]
            j = j - 1
            count = count + 1
        L[j] = x
    return count
