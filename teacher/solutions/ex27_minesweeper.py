import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

new_matrix = previous(24, "new_matrix")


def in_grid(G, i, j):
    return i >= 0 and i < len(G) and j >= 0 and j < len(G[0])


def count_neighbours(G, i, j):
    cpt = 0
    for di in range(-1, 2):
        for dj in range(-1, 2):
            if (di != 0 or dj != 0) and in_grid(G, i + di, j + dj):
                cpt = cpt + G[i + di][j + dj]
    return cpt


def minesweeper(G):
    N = new_matrix(len(G), len(G[0]), 0)
    for i in range(len(G)):
        for j in range(len(G[0])):
            if G[i][j] == 1:
                N[i][j] = -1
            else:
                N[i][j] = count_neighbours(G, i, j)
    return N


def count_isolated(G):
    cpt = 0
    for i in range(len(G)):
        for j in range(len(G[0])):
            if G[i][j] == 1 and count_neighbours(G, i, j) == 0:
                cpt = cpt + 1
    return cpt
