def arithmetic(L):
    if len(L) < 2:
        return 0
    ratio = L[1] - L[0]
    i = 1
    while i < len(L) - 1 and L[i + 1] - L[i] == ratio:
        i = i + 1
    if i < len(L) - 1:
        return 0
    return ratio


def check_lucas(L):
    i = 2
    while i < len(L) and L[i] == L[i - 1] + L[i - 2]:
        i = i + 1
    return i >= len(L)


def fibonacci_list(n):
    result = []
    for i in range(n):
        if i < 2:
            result.append(i)
        else:
            result.append(result[i - 1] + result[i - 2])
    return result
