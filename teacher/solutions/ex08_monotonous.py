from algo_quest import previous

is_sorted = previous(5, "is_sorted")
reverse = previous(7, "reverse")


def monotonous_v1(L):
    if is_sorted(L):
        return True
    reverse(L)
    result = is_sorted(L)
    reverse(L)
    return result


def monotonous(L):
    increasing = True
    decreasing = True
    i = 0
    while i < len(L) - 1 and (increasing or decreasing):
        if L[i] > L[i + 1]:
            increasing = False
        if L[i] < L[i + 1]:
            decreasing = False
        i = i + 1
    return increasing or decreasing


def strictly_monotonous(L):
    increasing = True
    decreasing = True
    i = 0
    while i < len(L) - 1 and (increasing or decreasing):
        if L[i] >= L[i + 1]:
            increasing = False
        if L[i] <= L[i + 1]:
            decreasing = False
        i = i + 1
    return increasing or decreasing
