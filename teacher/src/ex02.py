ID = 2
SLUG = "is_present"
TITLE = "Is it on the shelf?"
CHAPTER = 1

STORY = r'''
A visitor asks: "Do you have book 42?" Ada sighs: "You could count the copies
like yesterday... but would you walk the WHOLE library just to answer yes or no?"
'''

MISSION = r'''
Write two functions that both answer "is x somewhere in L?" (True / False):

  is_present_slow(x, L)   reuse your `count` from exercise 01 (already imported
                          for you below). One line.
  is_present(x, L)        the smart one: it must STOP as soon as x is found.
                          The tests spy on how many elements you read!

L must not be modified.
'''

EXAMPLES = r'''
>>> is_present(7, [3, 7, 1])
True
>>> is_present(9, [3, 7, 1])
False
>>> is_present(9, [])
False
'''

LINK = r'''
`count` (exercise 01) answers a bigger question than needed: it tells HOW MANY
when we only need IF. is_present_slow reuses it; is_present beats it.
(Later, in ex 17, the same "have I already seen this?" question will detect cycles.)
'''

TEAM = r'''
Estimate: if the book is in the list, how many elements do you read ON AVERAGE
with the smart version? And in the worst case? And if it is absent?
Agree on three numbers (in terms of n = length of the list) before coding.
'''

SOLO = r'''
BONUS  contains_all(L, M): True if EVERY element of M is present in L.
Use your is_present. How many elements are read in the worst case?
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your `count` from exercise 01 (or the Library's loan copy if yours isn't ready)
count = previous(1, "count")


def is_present_slow(x, L):
    """True if x is in L. Reuse count()."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_present(x, L):
    """True if x is in L. Must stop reading as soon as x is found."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def contains_all(L, M):
    """BONUS: True if every element of M is in L."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

count = previous(1, "count")


def is_present_slow(x, L):
    return count(x, L) > 0


def is_present(x, L):
    i = 0
    while i < len(L) and L[i] != x:
        i = i + 1
    return i < len(L)


def contains_all(L, M):
    for j in range(len(M)):
        if not is_present(M[j], L):
            return False
    return True
'''

TESTS = r'''
is_present = fn(EX, "is_present")
is_present_slow = fn(EX, "is_present_slow")
contains_all = fn(EX, "contains_all")


def test_slow_version_answers_correctly():
    eq(is_present_slow(7, [3, 7, 1]), True)
    eq(is_present_slow(9, [3, 7, 1]), False)
    eq(is_present_slow(9, []), False)


def test_present_and_absent():
    eq(is_present(7, [3, 7, 1]), True)
    eq(is_present(9, [3, 7, 1]), False)
    eq(is_present(9, []), False)


def test_first_and_last_positions():
    eq(is_present(3, [3, 7, 1]), True)
    eq(is_present(1, [3, 7, 1]), True)


def test_returns_a_real_boolean():
    check(is_present(3, [3]) is True, "is_present must return True (a boolean), not another value")
    check(is_present(4, [3]) is False, "is_present must return False (a boolean), not another value")


def test_stops_as_soon_as_found():
    L = Spy([5, 6, 7] + [1] * 5000)
    eq(is_present(5, L), True)
    fits(L.reads, 4, "list elements read", "Stop as soon as you have the answer: do not go on reading the rest of the list.")
    L = Spy([1] * 5000)
    L[10] = 42
    L.reset()
    eq(is_present(42, L), True)
    fits(L.reads, 13, "list elements read", "Stop as soon as you find x: do not go on reading the rest of the list.")


def test_absent_reads_each_element_at_most_once_or_twice():
    L = Spy(list(range(3000)))
    eq(is_present(-1, L), False)
    fits(L.reads, 2 * 3000 + 5, "list elements read")


def test_list_is_not_modified():
    L = [4, 5, 6]
    before = list(L)
    is_present(5, L)
    unchanged(before, L)


def test_bonus_contains_all():
    eq(contains_all([1, 2, 3, 4], [4, 2]), True)
    eq(contains_all([1, 2, 3, 4], [4, 9]), False)
    eq(contains_all([1, 2], []), True)
    eq(contains_all([], [1]), False)
'''

HINTS = [
    r'''
    is_present_slow: you already know HOW MANY copies exist. "Is it present?"
    is the same as "is that number greater than 0?".
    ''',
    r'''
    For the smart version, think of a WHILE loop instead of a for loop: you
    walk along the list with an index i and you stop either when i reaches the
    end, OR when L[i] is the value you want.
        i = 0
        while (i is still inside the list) and (L[i] is not x):
            i = i + 1
    After the loop: how do you know which of the two reasons made you stop?
    ''',
    r'''
    def is_present(x, L):
        i = 0
        while i < len(L) and L[i] != x:
            i = i + 1
        return i < len(L)

    ORDER MATTERS in the while condition: check i < len(L) FIRST, otherwise
    L[i] crashes when i == len(L). (`and` stops evaluating at the first False.)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Early exit with a WHILE loop and a two-part condition.
  • Short-circuit evaluation: `i < len(L) and L[i] != x` is safe because Python
    never evaluates L[i] when the first part is False. Swap the two parts and the
    program crashes. This exact trick appears in several past exams.
  • Reusing a function (count) is easy but can be wasteful: count reads ALL n
    elements even when the answer is known after 1.

COMPLEXITY (best / average / worst when x is present, n = len(L))
  • best: 1 read      • average: about n/2 reads      • worst: n reads
  • absent value: always n reads (you cannot know before looking at everything).

TRICK TO KEEP
  • Whenever the question is a yes/no, ask yourself: "can I stop early?"
    Exams explicitly grade optimisation: a correct but needlessly slow answer earns
    fewer points than an optimised one.

NEXT: where is the element? Exercise 03 returns positions instead of yes/no.
'''

TEACHER = dict(
    source="TD1 1.1 (is-present); exam 2017/2020 `test(x, L)` (search from the end)",
    level=2, minutes=10,
    trains="while + short-circuit, early exit, cost thinking",
    notes=r'''
Spy-based test enforces early exit. Look for students who write `for ... : if ...: return True` — also valid and fine!
''',
)
