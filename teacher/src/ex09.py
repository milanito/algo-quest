ID = 9
SLUG = "progressions"
TITLE = "Rules of the sequence"
CHAPTER = 2

STORY = r'''
In the Pattern Hall, two curators argue. One claims that the numbers on the
spines of a collection grow by a constant step. The other says each number is the
sum of the two before it. "Settle it", says Ada, "with code."
'''

MISSION = r'''
Two checks on a list of integers (the list is never modified):

  arithmetic(L)    L has at least 2 elements and each one is obtained by adding
                   the same constant to the previous one (the "ratio", or step).
                   If the ratio is NOT zero, return it. In every other case
                   (ratio 0, not arithmetic, fewer than 2 elements) return 0.

  check_lucas(L)   True if every element, starting from the third one, is the SUM
                   OF THE TWO PREVIOUS ones. The first two values are free.
                   [] , [x] and [x, y] are valid.

Both must stop as soon as the answer is known.
'''

EXAMPLES = r'''
>>> arithmetic([1, 2, 3, 4, 5, 6, 7])
1
>>> arithmetic([5, 8, 11, 14, 17])
3
>>> arithmetic([10, 7, 4])
-3
>>> arithmetic([1, 1, 1, 1, 1])
0
>>> arithmetic([12])
0
>>> check_lucas([0, 1, 1, 2, 3, 5, 8])
True
>>> check_lucas([-2, -1, -3, -4, -7])
True
>>> check_lucas([-2, -1, 0, 1, 2])
False
>>> check_lucas([])
True
'''

LINK = r'''
Same skeleton as is_sorted (ex 05): a rule that must hold for every neighbour
(or pair of neighbours). The twist: the rule is no longer "L[i] <= L[i+1]" but
a relation that uses a REFERENCE value (the ratio) or TWO previous cells.
check_lucas will meet Fibonacci again right here (bonus)!
'''

TEAM = r'''
For `arithmetic`: what is the ratio? When can you compute it? Is the answer 0
"no progression" or "progression of ratio 0"? Decide how the SAME return value
can be used for both, and discuss why the exam wants it that way.
'''

SOLO = r'''
BONUS  fibonacci_list(n): the first n terms of the Fibonacci sequence
0, 1, 1, 2, 3, 5, 8, ... ([] for n = 0, [0] for n = 1). Build it with a loop and
append. check_lucas must accept the result!
'''

ALLOW = []

STARTER = r'''
def arithmetic(L):
    """Ratio of the arithmetic progression L (non-zero), else 0."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def check_lucas(L):
    """True if each element (from the 3rd) is the sum of the two previous ones."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def fibonacci_list(n):
    """BONUS: the first n Fibonacci numbers, starting 0, 1, 1, 2..."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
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
'''

TESTS = r'''
arithmetic = fn(EX, "arithmetic")
check_lucas = fn(EX, "check_lucas")
fibonacci_list = fn(EX, "fibonacci_list")


@pytest.mark.parametrize("L,ratio", [
    ([1, 2, 3, 4, 5, 6, 7], 1),
    ([5, 8, 11, 14, 17], 3),
    ([10, 7, 4], -3),
    ([3, 9], 6),
    ([1, 1, 1, 1, 1], 0),
    ([12], 0),
    ([], 0),
    ([1, 2, 4], 0),
    ([1, 2, 3, 5], 0),
    ([0, 5, 10, 15, 21], 0),
    ([4, 4, 5], 0),
], ids=str)
def test_arithmetic(L, ratio):
    eq(arithmetic(L), ratio)


def test_arithmetic_stops_at_first_difference():
    L = Spy([1, 2, 4] + [0] * 5000)
    eq(arithmetic(L), 0)
    fits(L.reads, 10, "list elements read")


@pytest.mark.parametrize("L,expected", [
    ([], True), ([5], True), ([5, 9], True),
    ([0, 1, 1, 2, 3, 5, 8], True),
    ([-2, -1, -3, -4, -7], True),
    ([-2, -1, 0, 1, 2], False),
    ([1, 1, 2, 3, 6], False),
    ([2, 3, 5, 8, 13, 21, 35], False),
    ([0, 0, 0, 0], True),
], ids=str)
def test_check_lucas(L, expected):
    eq(check_lucas(L), expected)


def test_lucas_stops_at_first_error():
    L = Spy([1, 1, 5] + [2] * 5000)
    eq(check_lucas(L), False)
    fits(L.reads, 12, "list elements read")


def test_bonus_fibonacci_list():
    eq(fibonacci_list(0), [])
    eq(fibonacci_list(1), [0])
    eq(fibonacci_list(2), [0, 1])
    eq(fibonacci_list(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])
    check(check_lucas(fibonacci_list(30)) is True, "check_lucas should accept the Fibonacci list")
def test_check_lucas_every_position():
    eq(check_lucas([1, 1, 3]), False)
    eq(check_lucas([1, 2, 4]), False)
    eq(check_lucas([1, 2, 3, 4]), False)
    eq(check_lucas([0, 1, 1, 2, 4]), False)
    eq(check_lucas([2, 1, 3, 4, 7, 11]), True)

'''

HINTS = [
    r'''
    arithmetic: the ratio is determined by the FIRST two elements (L[1] - L[0]).
    The rest of the job is: is every other difference equal to that ratio?
    Careful with lists shorter than 2.
    ''',
    r'''
    Walk with i and keep going while the rule holds:
        arithmetic : L[i + 1] - L[i] == ratio
        check_lucas: L[i] == L[i - 1] + L[i - 2]     (start at i = 2)
    After the loop, did you reach the end? If not, a pair broke the rule.
    One last detail for arithmetic: a progression of ratio 0 must also return 0.
    ''',
    r'''
    def check_lucas(L):
        i = 2
        while i < len(L) and L[i] == L[i - 1] + L[i - 2]:
            i = i + 1
        return i >= len(L)

    def arithmetic(L):
        if len(L) < 2:
            return 0
        ratio = L[1] - L[0]
        i = 1
        while i < len(L) - 1 and L[i + 1] - L[i] == ratio:
            i = i + 1
        if i < len(L) - 1:
            return 0
        return ratio       # 0 if ratio is 0: nothing special to do!
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The "does a local rule hold EVERYWHERE?" loop (like is_sorted), with a rule
    that depends on a reference (the ratio) or on two earlier cells.
  • Special cases that come BEFORE the loop: fewer than 2 elements means there
    is no ratio. Handle them first, then loop in peace.
  • A return value that plays two roles: for `arithmetic`, "0" means "no
    progression OR constant list". Both are not-interesting and the exam asked
    for it. Be careful with such conventions: document them.
    (Info-sup 2019: arithmetic progression; Info-sup 2023: Lucas.)

TRICKS TO KEEP
  • Name the reference: `ratio = L[1] - L[0]`. Comparing with a named value
    reads far better than recomputing L[1] - L[0] inside the loop.
  • For rules involving i-1 and i-2, start the loop at i = 2: no negative index
    (L[-1] silently reads the LAST element in Python: a very nasty bug).

COMPLEXITY
  • Both are O(n) and stop at the first violation.
'''

TEACHER = dict(
    source="exam 2019-01 ex4 `arithmetic`; exam 2023-01 ex3 `check_lucas`",
    level=3, minutes=12,
    trains="local rule everywhere, reference value, negative-index trap",
    notes=r'''
Trap: L[i-2] with i < 2 reads from the end in Python (no crash, silent bug). The tests include [x, y, z] short examples.
''',
)
