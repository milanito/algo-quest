ID = 15
SLUG = "digits"
TITLE = "Taking numbers apart"
CHAPTER = 4

STORY = r'''
The Numbers Wing. Every book has a catalogue number, and Ada's cipher machine
needs them as separate digits. "Take them apart, put them back together, and
tell me their secrets."
'''

MISSION = r'''
Natural numbers only (n >= 0). The digit list has the LEAST significant digit
FIRST (the units digit is at index 0). No str() and no int():
only arithmetic with // and %.

  int_to_digits(n)       the digits of n in base 10; 0 gives [0].
  digits_to_int(D)       the number whose digits are D (same order). [] gives 0.
  sum_digits(n)          the sum of the digits of n.
  is_palindrome_number(n)  True if n reads the same from both ends (121, 7, 1221).
                         Use int_to_digits and is_palindrome from ex 07.
'''

EXAMPLES = r'''
>>> int_to_digits(1204)
[4, 0, 2, 1]
>>> int_to_digits(0)
[0]
>>> digits_to_int([4, 0, 2, 1])
1204
>>> sum_digits(1204)
7
>>> is_palindrome_number(1221)
True
>>> is_palindrome_number(1231)
False
'''

LINK = r'''
Chapter 3 turned characters into integers. Here integers become lists of digits,
so ALL your list tools (is_palindrome from ex 07, histogram from ex 12...) work
on numbers too. Changing the representation of data is a major algorithmic trick.
'''

TEAM = r'''
What do 1204 // 10 and 1204 % 10 give? Repeat it on paper until you reach 0 and
write down all the remainders. Why do the digits come out in reverse order?
And what is the very special case that a "while n > 0" loop forgets?
'''

SOLO = r'''
BONUS  digits_in_base(n, b): same as int_to_digits but in base b (2 <= b <= 10).
digits_in_base(10, 2) is [0, 1, 0, 1] (1010 in binary, units first).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your palindrome test from exercise 7
is_palindrome = previous(7, "is_palindrome")


def int_to_digits(n):
    """Digits of n, units first. 0 -> [0]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def digits_to_int(D):
    """Number whose digits are D (units first). [] -> 0."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def sum_digits(n):
    """Sum of the digits of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_palindrome_number(n):
    """True if the digits of n form a palindrome."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def digits_in_base(n, b):
    """BONUS: digits of n in base b, units first."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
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
'''

TESTS = r'''
int_to_digits = fn(EX, "int_to_digits")
digits_to_int = fn(EX, "digits_to_int")
sum_digits = fn(EX, "sum_digits")
is_palindrome_number = fn(EX, "is_palindrome_number")
digits_in_base = fn(EX, "digits_in_base")


@pytest.mark.parametrize("n,D", [
    (0, [0]), (7, [7]), (10, [0, 1]), (1204, [4, 0, 2, 1]), (987654321, [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    (1000000, [0, 0, 0, 0, 0, 0, 1]),
])
def test_int_to_digits(n, D):
    eq(int_to_digits(n), D)


@pytest.mark.parametrize("D,n", [
    ([], 0), ([0], 0), ([4, 0, 2, 1], 1204), ([0, 1], 10), ([9], 9), ([0, 0, 3], 300),
])
def test_digits_to_int(D, n):
    eq(digits_to_int(D), n)


def test_round_trip():
    for n in (0, 5, 10, 99, 100, 123456, 90009):
        eq(digits_to_int(int_to_digits(n)), n)


def test_sum_digits():
    eq(sum_digits(0), 0)
    eq(sum_digits(1204), 7)
    eq(sum_digits(999), 27)
    eq(sum_digits(100000), 1)


def test_is_palindrome_number():
    for n in (0, 7, 11, 121, 1221, 12321, 10001):
        eq(is_palindrome_number(n), True)
    for n in (10, 12, 1231, 1220, 100):
        eq(is_palindrome_number(n), False)


def test_no_strings_allowed():
    L = int_to_digits(305)
    check(isinstance(L, list), "int_to_digits must return a list")
    for d in L:
        check(isinstance(d, int), "the digits must be integers, not characters")


def test_bonus_digits_in_base():
    eq(digits_in_base(10, 2), [0, 1, 0, 1])
    eq(digits_in_base(0, 2), [0])
    eq(digits_in_base(255, 8), [7, 7, 3])
    eq(digits_in_base(1204, 10), [4, 0, 2, 1])
def test_no_str_or_int_conversion():
    for name in ("int_to_digits", "digits_to_int", "sum_digits", "is_palindrome_number", "digits_in_base"):
        bad = calls_in(EX, name) & {"str", "int"}
        check(not bad, "%s must only use arithmetic (// and %%), not %s()" % (name, sorted(bad)[0] if bad else ""))

'''

HINTS = [
    r'''
    n % 10 is the last digit. n // 10 is n without its last digit. Repeat until
    nothing is left. The digits come out units-first, which is exactly the order we want.
    ''',
    r'''
    Beware of 0: a loop "while n > 0" never runs and gives []. The answer must be [0].
    digits_to_int: either go from the last cell to the first (n = n * 10 + D[i]),
    or use a weight that you multiply by 10 at each step (units, tens, hundreds...).
    ''',
    r'''
    def int_to_digits(n):
        result = []
        while n > 0:
            result.append(n % 10)
            n = n // 10
        if len(result) == 0:
            result.append(0)
        return result

    def digits_to_int(D):
        n = 0
        for i in range(len(D) - 1, -1, -1):
            n = n * 10 + D[i]
        return n
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The two magic operators % 10 (last digit) and // 10 (drop it). They give you
    access to the digits of ANY number, in ANY base b (replace 10 by b).
  • Reusing list tools on numbers: is_palindrome_number is a one-liner.
  • The zero special case: the loop "while n > 0" ignores 0 entirely.

TRICKS TO KEEP
  • Horner's rule: n = n * 10 + d rebuilds a number digit by digit, in a single
    pass and with no powers.
  • Number of digits of n is about log10(n): the cost of these loops is
    logarithmic in the VALUE of n.

COMPLEXITY
  • O(number of digits) for all functions.
'''

TEACHER = dict(
    source="exam 2017 `digits`-style questions, TD1 numeric exercises",
    level=3, minutes=12,
    trains="digit extraction, Horner, zero special case, changing representation",
    notes=r'''
Students forget 0. The bonus covers base conversion, which appears in many exams.
''',
)
