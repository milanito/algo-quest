def new_list(n, val):
    result = []
    for i in range(n):
        result.append(val)
    return result


def histogram(L, size):
    H = new_list(size, 0)
    for i in range(len(L)):
        H[L[i]] = H[L[i]] + 1
    return H


def cumulative(H):
    C = []
    total = 0
    for i in range(len(H)):
        total = total + H[i]
        C.append(total)
    return C
