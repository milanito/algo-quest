ID = 20
SLUG = "binary_search"
TITLE = "Guess the shelf"
CHAPTER = 6

STORY = r'''
Chapter 6: the Fast Corridor. A shelf with one million sorted books. "Looking at
each book is silly", says Ada. "Open the middle one. Too big? Forget the whole
right half. Repeat." How many books will you open?
'''

MISSION = r'''
L is SORTED in increasing order (values may repeat). Write:

  binary_search(L, x)   True if x is in L. At most about 2 x log2(n) + 4 reads of L.
  lower_bound(L, x)     the index of the FIRST element >= x (len(L) if all are < x).
                        Same cost limit. Useful to count and to insert.
  count_sorted(L, x)    how many times x appears in L, in logarithmic time,
                        using lower_bound twice (x and x + 1 for integers).
'''

EXAMPLES = r'''
>>> binary_search([1, 3, 3, 5, 8, 13], 5)
True
>>> binary_search([1, 3, 3, 5, 8, 13], 4)
False
>>> lower_bound([1, 3, 3, 5, 8, 13], 3)
1
>>> lower_bound([1, 3, 3, 5, 8, 13], 100)
6
>>> count_sorted([1, 3, 3, 3, 5], 3)
3
'''

LINK = r'''
Ex 02 (is_present) and ex 03 (first_index) did this in n steps on any list. When
the list is SORTED (ex 05 checks it, ex 18/19/14 produce it) you can do much better.
'''

TEAM = r'''
Play the game: one person thinks of a number between 1 and 1000, the others find
it with yes/no questions "is it bigger than ...?". What is the maximum number of
questions? Why is it related to the number of times you can halve 1000?
'''

SOLO = r'''
BONUS  integer_sqrt(n): the largest integer r with r*r <= n, found by binary search
on the VALUE r (no list!). Must work for n up to 10**12 instantly.
'''

ALLOW = []

STARTER = r'''
def binary_search(L, x):
    """True if x is in the sorted list L (about log2(n) reads)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def lower_bound(L, x):
    """Index of the first element >= x in sorted L (len(L) if none)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_sorted(L, x):
    """Number of occurrences of the integer x in sorted L, in log time."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def integer_sqrt(n):
    """BONUS: biggest r such that r * r <= n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def lower_bound(L, x):
    low = 0
    high = len(L)
    while low < high:
        mid = (low + high) // 2
        if L[mid] < x:
            low = mid + 1
        else:
            high = mid
    return low


def binary_search(L, x):
    i = lower_bound(L, x)
    return i < len(L) and L[i] == x


def count_sorted(L, x):
    return lower_bound(L, x + 1) - lower_bound(L, x)


def integer_sqrt(n):
    low = 0
    high = n + 1
    while high - low > 1:
        mid = (low + high) // 2
        if mid * mid <= n:
            low = mid
        else:
            high = mid
    return low
'''

TESTS = r'''
import random

binary_search = fn(EX, "binary_search")
lower_bound = fn(EX, "lower_bound")
count_sorted = fn(EX, "count_sorted")
integer_sqrt = fn(EX, "integer_sqrt")

L0 = [1, 3, 3, 5, 8, 13]


def test_binary_search_examples():
    for x in L0:
        eq(binary_search(list(L0), x), True)
    for x in (0, 2, 4, 6, 100):
        eq(binary_search(list(L0), x), False)
    eq(binary_search([], 3), False)
    eq(binary_search([3], 3), True)
    eq(binary_search([3], 4), False)


def test_lower_bound_examples():
    eq(lower_bound(L0, 3), 1)
    eq(lower_bound(L0, 4), 3)
    eq(lower_bound(L0, 0), 0)
    eq(lower_bound(L0, 13), 5)
    eq(lower_bound(L0, 100), 6)
    eq(lower_bound([], 5), 0)
    eq(lower_bound([2, 2, 2, 2], 2), 0)


def test_matches_brute_force():
    rnd = random.Random(31)
    for _ in range(100):
        n = rnd.randint(0, 20)
        L = []
        v = 0
        for _ in range(n):
            v += rnd.randint(0, 3)
            L.append(v)
        x = rnd.randint(-1, v + 2)
        first = n
        for i in range(n):
            if L[i] >= x:
                first = i
                break
        eq(lower_bound(list(L), x), first)
        eq(binary_search(list(L), x), x in L)


def test_logarithmic_reads_binary_search():
    n = 1 << 16
    L = Spy(list(range(0, 2 * n, 2)))
    eq(binary_search(L, 12345 * 2), True)
    fits(L.reads, 2 * 16 + 6, "list elements read")
    L.reset()
    eq(binary_search(L, 7), False)
    fits(L.reads, 2 * 16 + 6, "list elements read")


def test_logarithmic_reads_lower_bound():
    n = 1 << 16
    L = Spy([i // 3 for i in range(n)])
    lower_bound(L, 777)
    fits(L.reads, 2 * 16 + 6, "list elements read")


def test_count_sorted():
    eq(count_sorted([1, 3, 3, 3, 5], 3), 3)
    eq(count_sorted([1, 3, 3, 3, 5], 4), 0)
    eq(count_sorted([], 1), 0)
    eq(count_sorted([2, 2, 2], 2), 3)
    eq(count_sorted([1, 2], 9), 0)


def test_count_sorted_is_logarithmic():
    n = 1 << 16
    L = Spy([i // 1000 for i in range(n)])
    eq(count_sorted(L, 5), 1000)
    fits(L.reads, 4 * 16 + 12, "list elements read")


def test_bonus_integer_sqrt():
    eq(integer_sqrt(0), 0)
    eq(integer_sqrt(1), 1)
    eq(integer_sqrt(15), 3)
    eq(integer_sqrt(16), 4)
    eq(integer_sqrt(10 ** 12), 10 ** 6)
    eq(integer_sqrt(10 ** 12 - 1), 10 ** 6 - 1)
def test_bonus_integer_sqrt_huge():
    eq(integer_sqrt(10 ** 18), 10 ** 9)
    eq(integer_sqrt(10 ** 18 - 1), 10 ** 9 - 1)
    eq(integer_sqrt(2 * 10 ** 18), 1414213562)

'''

HINTS = [
    r'''
    Keep a search zone [low, high[ in which the answer must be. At each turn look at
    the MIDDLE cell: if it is too small, the answer is to its right, otherwise
    the answer is at mid or to its left. The zone is cut in half every time.
    ''',
    r'''
    lower_bound:
        low = 0
        high = len(L)
        while low < high:
            mid = (low + high) // 2
            if L[mid] < x:
                low = mid + 1
            else:
                high = mid
        return low
    Then binary_search is: is low a valid index AND L[low] == x?
    count_sorted: lower_bound(x + 1) - lower_bound(x).
    ''',
    r'''
    def lower_bound(L, x):
        low = 0
        high = len(L)
        while low < high:
            mid = (low + high) // 2
            if L[mid] < x:
                low = mid + 1
            else:
                high = mid
        return low

    def binary_search(L, x):
        i = lower_bound(L, x)
        return i < len(L) and L[i] == x

    def count_sorted(L, x):
        return lower_bound(L, x + 1) - lower_bound(L, x)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • DICHOTOMY: halving the search zone each turn. 1 million elements: 20 steps.
    1 billion: 30 steps.
  • Loop invariant with half-open intervals [low, high[: the answer is ALWAYS
    inside. The loop ends when the zone is empty.
  • Lower bound as the Swiss-army knife: membership, counting, insertion point.

TRICKS TO KEEP
  • Do not search a value, search a POSITION where a yes/no property
    (L[i] >= x) flips from False to True. That is robust with duplicates.
  • The same idea works WITHOUT a list when the property is monotonic
    (integer_sqrt): any monotone yes/no function can be binary searched.
  • The classic bug: infinite loop when mid never moves. With [low, high[ and
    low = mid + 1 / high = mid, the zone strictly shrinks every time.

COMPLEXITY
  • O(log n) time, O(1) memory. Precondition: the list is SORTED — sorting costs
    O(n log n) once, then every search is cheap.
'''

TEACHER = dict(
    source="classic; Info-sup dichotomy questions (several exams)",
    level=5, minutes=20,
    trains="dichotomy, half-open invariant, monotone predicate",
    notes=r'''
Students typically write the closed-interval version with off-by-one errors; the tests include duplicates and values outside the range to expose them.
''',
)
