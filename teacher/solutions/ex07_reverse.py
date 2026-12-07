from algo_quest import previous

swap = previous(6, "swap")


def reverse(L):
    for i in range(len(L) // 2):
        swap(L, i, len(L) - 1 - i)


def is_palindrome(L):
    i = 0
    j = len(L) - 1
    while i < j and L[i] == L[j]:
        i = i + 1
        j = j - 1
    return i >= j
