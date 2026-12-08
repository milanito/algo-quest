import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

new_list = previous(12, "new_list")


def new_matrix(rows, cols, val):
    M = []
    for i in range(rows):
        M.append(new_list(cols, val))
    return M


def identity(n):
    M = new_matrix(n, n, 0)
    for i in range(n):
        M[i][i] = 1
    return M


def transpose(M):
    T = new_matrix(len(M[0]), len(M), 0)
    for i in range(len(M)):
        for j in range(len(M[0])):
            T[j][i] = M[i][j]
    return T


def is_symmetric(M):
    if len(M) != len(M[0]):
        return False
    for i in range(len(M)):
        for j in range(i + 1, len(M)):
            if M[i][j] != M[j][i]:
                return False
    return True


def rotate_right(M):
    rows = len(M)
    cols = len(M[0])
    R = new_matrix(cols, rows, 0)
    for i in range(rows):
        for j in range(cols):
            R[j][rows - 1 - i] = M[i][j]
    return R
