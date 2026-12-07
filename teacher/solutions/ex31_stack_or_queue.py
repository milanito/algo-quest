def simulate_stack(log):
    stack = []
    for k in range(len(log)):
        (op, v) = log[k]
        if op == "in":
            stack.append(v)
        else:
            if len(stack) == 0 or stack.pop() != v:
                return False
    return True


def simulate_queue(log):
    queue = []
    head = 0
    for k in range(len(log)):
        (op, v) = log[k]
        if op == "in":
            queue.append(v)
        else:
            if head >= len(queue) or queue[head] != v:
                return False
            head = head + 1
    return True


def classify(log):
    s = simulate_stack(log)
    q = simulate_queue(log)
    if s and q:
        return "both"
    if s:
        return "stack"
    if q:
        return "queue"
    return "neither"


def min_on_top(log):
    stack = []
    best = None
    for k in range(len(log)):
        (op, v) = log[k]
        if op == "in":
            stack.append(v)
        else:
            stack.pop()
        if len(stack) > 0:
            top = stack[len(stack) - 1]
            if best is None or top < best:
                best = top
    return best
