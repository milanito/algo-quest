def lower_bound(L, x):
    low = 0
    high = len(L)
    while low < high:
        mid = (low + high) // 2
        if L[mid] < x:
            low = mid + 1
        else:
            high = mid
    return low


def binary_search(L, x):
    i = lower_bound(L, x)
    return i < len(L) and L[i] == x


def count_sorted(L, x):
    return lower_bound(L, x + 1) - lower_bound(L, x)


def integer_sqrt(n):
    low = 0
    high = n + 1
    while high - low > 1:
        mid = (low + high) // 2
        if mid * mid <= n:
            low = mid
        else:
            high = mid
    return low
