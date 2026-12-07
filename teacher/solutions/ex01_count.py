def count(x, L):
    cpt = 0
    for i in range(len(L)):
        if L[i] == x:
            cpt = cpt + 1
    return cpt


def count_between(lo, hi, L):
    cpt = 0
    for i in range(len(L)):
        if lo <= L[i] <= hi:
            cpt = cpt + 1
    return cpt
