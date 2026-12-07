def first_index(x, L):
    i = 0
    while i < len(L) and L[i] != x:
        i = i + 1
    if i < len(L):
        return i
    return -1


def last_index(x, L):
    i = len(L) - 1
    while i >= 0 and L[i] != x:
        i = i - 1
    return i


def all_indexes(x, L):
    result = []
    for i in range(len(L)):
        if L[i] == x:
            result.append(i)
    return result
