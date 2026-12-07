ID = 33
SLUG = "kaprekar"
TITLE = "The magic constant 6174"
CHAPTER = 8

STORY = r'''
In the Forbidden Wing a mathematician left a riddle on a wall: "Take any four-digit
number. Arrange its digits to make the biggest and the smallest number you can.
Subtract. Repeat. You will always end at the same place." Ada wants you to prove it —
for all 10 000 numbers.
'''

MISSION = r'''
A number n between 0 and 9999 is written with EXACTLY 4 digits (pad with zeros on the
left: 7 is 0007). If the four digits are all equal (0000, 1111, ..., 9999) the number is
FORBIDDEN: raise Exception("repdigit").

  kaprekar_step(n)       biggest arrangement of the digits of n minus smallest arrangement
                         (the smallest one may start with zeros: 0378). Use the digit tools
                         of ex 15 and counting_sort (ex 14).
  kaprekar_sequence(n)   the list n, step(n), step(step(n)), ... stopped as soon as a value
                         EQUALS the previous one (that final repeated value is included
                         once more, so the list ends with two identical numbers).
  kaprekar_steps(n)      how many steps are needed to reach 6174 (0 for 6174 itself).
  hardest_kaprekar()     the largest number of steps over ALL allowed n in [0, 9999].
'''

EXAMPLES = r'''
>>> kaprekar_step(3524)         # 5432 - 2345
3087
>>> kaprekar_sequence(3524)
[3524, 3087, 8352, 6174, 6174]
>>> kaprekar_steps(3524)
3
>>> kaprekar_steps(6174)
0
>>> kaprekar_step(1111)
Exception: repdigit
'''

LINK = r'''
It chains int_to_digits and digits_to_int (ex 15), counting_sort (ex 14) and the
stopping logic of hailstone and happy numbers (ex 16, 17): a process that repeats a
function until something stabilises. This is the "fixed point" version.
'''

TEAM = r'''
Padding! The number 0099 has digits 0, 0, 9, 9. What does int_to_digits(99) give?
How do you get four digits every time? Then: the BIGGEST arrangement is the digits in
decreasing order, and digits_to_int (units first) reads a list from the units. Which
order must the sorted list have to give the biggest number? The smallest?
'''

SOLO = r'''
BONUS  kaprekar_histogram(): a list H of length 8 where H[s] is the number of allowed n in
[0, 9999] that need exactly s steps (the histogram idea from ex 12!). Print nothing.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your earlier work
int_to_digits = previous(15, "int_to_digits")
digits_to_int = previous(15, "digits_to_int")
counting_sort = previous(14, "counting_sort")
histogram = previous(12, "histogram")


def kaprekar_step(n):
    """Biggest arrangement - smallest arrangement of the 4 digits of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kaprekar_sequence(n):
    """n, step(n), ... until a value is repeated (included)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kaprekar_steps(n):
    """Number of steps to reach 6174."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def hardest_kaprekar():
    """Largest number of steps over all allowed n in [0, 9999]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kaprekar_histogram():
    """BONUS: H[s] = number of allowed n that need exactly s steps (len(H) == 8)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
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
'''

TESTS = r'''
kaprekar_step = fn(EX, "kaprekar_step")
kaprekar_sequence = fn(EX, "kaprekar_sequence")
kaprekar_steps = fn(EX, "kaprekar_steps")
hardest_kaprekar = fn(EX, "hardest_kaprekar")
kaprekar_histogram = fn(EX, "kaprekar_histogram")


def ref_step(n):
    s = "%04d" % n
    d = sorted(s)
    return int("".join(reversed(d))) - int("".join(d))


def test_step_examples():
    eq(kaprekar_step(3524), 3087)
    eq(kaprekar_step(3087), 8352)
    eq(kaprekar_step(8352), 6174)
    eq(kaprekar_step(6174), 6174)


def test_zero_padding():
    eq(kaprekar_step(1), ref_step(1))
    eq(kaprekar_step(99), ref_step(99))
    eq(kaprekar_step(100), ref_step(100))
    eq(kaprekar_step(1000), 999)


def test_step_matches_reference_on_many_numbers():
    for n in range(0, 10000, 37):
        if len(set("%04d" % n)) > 1:
            eq(kaprekar_step(n), ref_step(n))


def test_repdigits_are_forbidden():
    for n in (0, 1111, 2222, 9999):
        e = raises(kaprekar_step, n)
        check(str(e) == "repdigit", 'the message must be exactly "repdigit", you wrote %r' % str(e))


def test_sequence():
    eq(kaprekar_sequence(3524), [3524, 3087, 8352, 6174, 6174])
    eq(kaprekar_sequence(6174), [6174, 6174])
    eq(kaprekar_sequence(1000), [1000, 999, 8991, 8082, 8532, 6174, 6174])


def test_steps():
    eq(kaprekar_steps(6174), 0)
    eq(kaprekar_steps(3524), 3)
    eq(kaprekar_steps(1000), 5)
    eq(kaprekar_steps(2111), 5)


def test_hardest():
    eq(hardest_kaprekar(), 7)


def test_bonus_histogram():
    H = kaprekar_histogram()
    eq(len(H), 8)
    eq(H[0], 1, what="H[0]")
    eq(sum(H), 9990, what="sum of H")
'''

HINTS = [
    r'''
    Get the 4 digits with int_to_digits and PAD with zeros until the list has 4 cells
    (int_to_digits(99) has only 2!). Forbidden if all four are equal.
    ''',
    r'''
    Sort the 4 digits with counting_sort(D, 10): the list is increasing, units FIRST.
    digits_to_int of that list reads the LAST digit (the biggest) as the most
    significant: that's the BIGGEST arrangement. The SMALLEST arrangement is the same
    list read backwards: build a reversed copy and give it to digits_to_int.
    kaprekar_step is their difference.
    ''',
    r'''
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
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • A big chain of your OWN earlier functions, each doing one small job
    (digits → sort → rebuild → subtract). Debugging is easy because every brick is tested.
  • FIXED POINT iteration: apply f until f(x) == x. The loop condition is "the new value
    differs from the old one".
  • Exhaustive verification: looping over all 10 000 inputs to confirm a mathematical
    claim (max 7 steps) — a computer is a great tool for conjectures.

TRICKS TO KEEP
  • Fixed-width representations: always pad. A leading zero IS a digit.
  • Convention bugs hide in orientation (units first vs last): write a 3-line example
    and check BOTH reading directions before coding.

COMPLEXITY
  • One step: O(4 + 10) operations. hardest_kaprekar: 10 000 x at most 7 steps.
'''

TEACHER = dict(
    source="exam 2019/2021 `kaprekar` question — rebuilt from earlier exercises",
    level=6, minutes=25,
    trains="chaining of own functions, padding, fixed point, exhaustive check",
    notes=r'''
Orientation pitfalls on digits_to_int / sorted list. The sequence includes the repeated final value per the exam convention.
''',
)
