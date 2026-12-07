def swap(L, i, j):
    tmp = L[i]
    L[i] = L[j]
    L[j] = tmp


def replace_all(L, x, y):
    for i in range(len(L)):
        if L[i] == x:
            L[i] = y


def rotate_left(L):
    if len(L) > 1:
        first = L[0]
        for i in range(len(L) - 1):
            L[i] = L[i + 1]
        L[len(L) - 1] = first
