import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from algo_quest import previous

is_palindrome = previous(7, "is_palindrome")


def digits_in_base(n, b):
    result = []
    while n > 0:
        result.append(n % b)
        n = n // b
    if len(result) == 0:
        result.append(0)
    return result


def int_to_digits(n):
    return digits_in_base(n, 10)


def digits_to_int(D):
    n = 0
    for i in range(len(D) - 1, -1, -1):
        n = n * 10 + D[i]
    return n


def sum_digits(n):
    total = 0
    while n > 0:
        total = total + n % 10
        n = n // 10
    return total


def is_palindrome_number(n):
    return is_palindrome(int_to_digits(n))
