import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

binary_search = previous(20, "binary_search")


def search_rows(M, x):
    for i in range(len(M)):
        if binary_search(M[i], x):
            return True
    return False


def search_matrix(M, x):
    i = 0
    j = len(M[0]) - 1
    while i < len(M) and j >= 0:
        if M[i][j] == x:
            return True
        if M[i][j] > x:
            j = j - 1
        else:
            i = i + 1
    return False


def count_less(M, x):
    rows = len(M)
    i = 0
    j = len(M[0]) - 1
    total = 0
    while i < rows and j >= 0:
        if M[i][j] < x:
            total = total + j + 1
            i = i + 1
        else:
            j = j - 1
    return total


def kth_in_matrix(M, k):
    low = M[0][0]
    high = M[len(M) - 1][len(M[0]) - 1]
    while low < high:
        mid = (low + high) // 2
        if count_less(M, mid + 1) >= k:
            high = mid
        else:
            low = mid + 1
    return low
