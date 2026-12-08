import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

histogram = previous(12, "histogram")


def row_sum(M, i):
    total = 0
    for j in range(len(M[i])):
        total = total + M[i][j]
    return total


def col_sum(M, j):
    total = 0
    for i in range(len(M)):
        total = total + M[i][j]
    return total


def diagonals(M):
    n = len(M)
    main = 0
    anti = 0
    for i in range(n):
        main = main + M[i][i]
        anti = anti + M[i][n - 1 - i]
    return (main, anti)


def is_magic(M):
    (main, anti) = diagonals(M)
    if main != anti:
        return False
    for k in range(len(M)):
        if row_sum(M, k) != main or col_sum(M, k) != main:
            return False
    return True


def is_perfect_magic(M):
    n = len(M)
    values = []
    for i in range(n):
        for j in range(n):
            if M[i][j] < 1 or M[i][j] > n * n:
                return False
            values.append(M[i][j])
    H = histogram(values, n * n + 1)
    for v in range(1, n * n + 1):
        if H[v] != 1:
            return False
    return is_magic(M)


def magic_constant(n):
    total = 0
    for v in range(1, n * n + 1):
        total = total + v
    return total // n
