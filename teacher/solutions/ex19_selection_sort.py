from algo_quest import previous

swap = previous(6, "swap")


def index_of_min(L, start):
    best = start
    for i in range(start + 1, len(L)):
        if L[i] < L[best]:
            best = i
    return best


def selection_sort(L):
    for i in range(len(L) - 1):
        m = index_of_min(L, i)
        if m != i:
            swap(L, i, m)


def selection_sort_max(L):
    for end in range(len(L) - 1, 0, -1):
        best = 0
        for i in range(1, end + 1):
            if L[i] > L[best]:
                best = i
        if best != end:
            swap(L, best, end)
