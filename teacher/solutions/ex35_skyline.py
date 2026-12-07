from algo_quest import previous

new_list = previous(12, "new_list")


def trapped_water(H):
    n = len(H)
    if n == 0:
        return 0
    left = new_list(n, 0)
    left[0] = H[0]
    for i in range(1, n):
        left[i] = H[i] if H[i] > left[i - 1] else left[i - 1]
    right_best = 0
    total = 0
    for i in range(n - 1, -1, -1):
        if H[i] > right_best:
            right_best = H[i]
        limit = left[i] if left[i] < right_best else right_best
        total = total + limit - H[i]
    return total


def largest_banner(H):
    best = 0
    stack = []
    for i in range(len(H) + 1):
        h = H[i] if i < len(H) else 0
        while len(stack) > 0 and H[stack[len(stack) - 1]] >= h:
            height = H[stack.pop()]
            if len(stack) == 0:
                width = i
            else:
                width = i - stack[len(stack) - 1] - 1
            if height * width > best:
                best = height * width
        stack.append(i)
    return best


def trapped_water_one_pass(H):
    i = 0
    j = len(H) - 1
    best_left = 0
    best_right = 0
    total = 0
    while i < j:
        if H[i] < H[j]:
            if H[i] > best_left:
                best_left = H[i]
            else:
                total = total + best_left - H[i]
            i = i + 1
        else:
            if H[j] > best_right:
                best_right = H[j]
            else:
                total = total + best_right - H[j]
            j = j - 1
    return total
