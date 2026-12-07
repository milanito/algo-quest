def is_sorted(L):
    i = 0
    while i < len(L) - 1 and L[i] <= L[i + 1]:
        i = i + 1
    return i >= len(L) - 1


def is_strictly_sorted(L):
    i = 0
    while i < len(L) - 1 and L[i] < L[i + 1]:
        i = i + 1
    return i >= len(L) - 1
