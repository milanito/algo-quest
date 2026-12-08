import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

int_to_digits = previous(15, "int_to_digits")
digits_to_int = previous(15, "digits_to_int")
counting_sort = previous(14, "counting_sort")
histogram = previous(12, "histogram")


def kaprekar_step(n):
    D = int_to_digits(n)
    while len(D) < 4:
        D.append(0)
    if D[0] == D[1] and D[1] == D[2] and D[2] == D[3]:
        raise Exception("repdigit")
    A = counting_sort(D, 10)
    biggest = digits_to_int(A)
    R = []
    for i in range(len(A) - 1, -1, -1):
        R.append(A[i])
    smallest = digits_to_int(R)
    return biggest - smallest


def kaprekar_sequence(n):
    result = [n]
    nxt = kaprekar_step(n)
    while nxt != result[len(result) - 1]:
        result.append(nxt)
        nxt = kaprekar_step(nxt)
    result.append(nxt)
    return result


def kaprekar_steps(n):
    steps = 0
    while n != 6174:
        n = kaprekar_step(n)
        steps = steps + 1
    return steps


def _allowed(n):
    D = int_to_digits(n)
    while len(D) < 4:
        D.append(0)
    return not (D[0] == D[1] and D[1] == D[2] and D[2] == D[3])


def hardest_kaprekar():
    best = 0
    for n in range(10000):
        if _allowed(n):
            s = kaprekar_steps(n)
            if s > best:
                best = s
    return best


def kaprekar_histogram():
    steps = []
    for n in range(10000):
        if _allowed(n):
            steps.append(kaprekar_steps(n))
    return histogram(steps, 8)
