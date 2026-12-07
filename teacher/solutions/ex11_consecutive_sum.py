def consecutive_sum(L, S):
    left = 0
    total = 0
    for right in range(len(L)):
        total = total + L[right]
        while total > S:
            total = total - L[left]
            left = left + 1
        if total == S:
            return True
    return False


def max_window_sum(L, k):
    if len(L) < k or k <= 0:
        return -1
    window = 0
    for i in range(k):
        window = window + L[i]
    best = window
    for i in range(k, len(L)):
        window = window + L[i] - L[i - k]
        if window > best:
            best = window
    return best
