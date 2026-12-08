import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

count_neighbours = previous(27, "count_neighbours")
new_matrix = previous(24, "new_matrix")


def next_generation(G):
    N = new_matrix(len(G), len(G[0]), 0)
    for i in range(len(G)):
        for j in range(len(G[0])):
            c = count_neighbours(G, i, j)
            if G[i][j] == 1 and (c == 2 or c == 3):
                N[i][j] = 1
            elif G[i][j] == 0 and c == 3:
                N[i][j] = 1
    return N


def evolve(G, n):
    for _ in range(n):
        G = next_generation(G)
    return G


def population(G):
    total = 0
    for i in range(len(G)):
        for j in range(len(G[0])):
            total = total + G[i][j]
    return total


def _same(A, B):
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def is_stable(G):
    return _same(G, next_generation(G))


def period(G, limit):
    H = G
    for p in range(1, limit + 1):
        H = next_generation(H)
        if _same(G, H):
            return p
    return 0
