def min_max_positions(L):
    if len(L) == 0:
        raise Exception("empty list")
    imin = 0
    imax = 0
    for i in range(1, len(L)):
        if L[i] < L[imin]:
            imin = i
        if L[i] > L[imax]:
            imax = i
    return (imin, imax)


def value_range(L):
    (imin, imax) = min_max_positions(L)
    return L[imax] - L[imin]
