def hill(L):
    n = len(L)
    if n == 0:
        raise Exception("Empty list")
    i = 0
    while i < n - 1 and L[i] < L[i + 1]:
        i = i + 1
    j = i + 1
    while j < n - 1 and L[j] > L[j + 1]:
        j = j + 1
    if j < n - 1:
        return -1
    return L[i]


def count_peaks(L):
    cpt = 0
    for i in range(1, len(L) - 1):
        if L[i - 1] < L[i] and L[i] > L[i + 1]:
            cpt = cpt + 1
    return cpt
