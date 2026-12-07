ID = 8
SLUG = "monotonous"
TITLE = "Up, down, or flat?"
CHAPTER = 2

STORY = r'''
Welcome to the Pattern Hall. Ada shows you a wall of price curves: "A book
price that only goes up — or only goes down — is monotonous: easy to forecast.
Which curves are boring?"
'''

MISSION = r'''
A list is MONOTONOUS if it is entirely non-decreasing (1, 2, 2, 5) OR entirely
non-increasing (9, 4, 4, 1). Constant lists count, and so do [] and [x].

Write two versions:

  monotonous_v1(L)   the quick-and-dirty one: reuse is_sorted (ex 05) and
                     reverse (ex 07). L must be EXACTLY as before when you return.
  monotonous(L)      the elegant one: a single pass, no reverse, stops as soon
                     as the answer is known (the tests spy on your reads).
'''

EXAMPLES = r'''
>>> monotonous([1, 2, 2, 5])
True
>>> monotonous([5, 5, 2, 1])
True
>>> monotonous([5, 5, 5, 5])
True
>>> monotonous([5, 5, 5, 6, 4, 3, 2, 1])
False
>>> monotonous([1, 2, 3, 2, 1])
False
>>> monotonous([])
True
'''

LINK = r'''
v1 chains your previous work: is_sorted (05) + reverse (07). It works, but it
reads the list up to twice and touches it (it must put it back!). v2 is the
"real" algorithm. Same story as ex 02: reusing is quick, optimising is better.
'''

TEAM = r'''
Imagine the list [4, 4, 4, 7, 6]. What is the information you must remember
while walking from the left to the right? (Hint: after seeing 4,4,4,7 what do you
already know about the whole list?) Name the variables you will need.
'''

SOLO = r'''
BONUS  strictly_monotonous(L): strictly increasing or strictly decreasing
(no equal neighbours at all; [] and [x] are fine, [5, 5] is not).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 tools from your previous exercises
is_sorted = previous(5, "is_sorted")
reverse = previous(7, "reverse")


def monotonous_v1(L):
    """Reuse is_sorted and reverse. L must be unchanged when you return."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def monotonous(L):
    """Single pass, early exit."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def strictly_monotonous(L):
    """BONUS: strictly increasing or strictly decreasing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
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
'''

TESTS = r'''
monotonous = fn(EX, "monotonous")
monotonous_v1 = fn(EX, "monotonous_v1")
strictly_monotonous = fn(EX, "strictly_monotonous")

CASES = [
    ([], True), ([3], True), ([1, 2, 3, 4, 5], True), ([5, 5, 5, 5], True),
    ([5, 4, 3, 2, 1], True), ([5, 5, 2, 1], True), ([1, 1, 2, 2, 2], True),
    ([5, 5, 5, 6, 4, 3, 2, 1], False), ([1, 2, 3, 2, 1], False), ([2, 1, 2], False),
    ([1, 2, 1], False), ([3, 3, 1, 3], False),
    ([1, 2, 2, 1], False), ([3, 3, 1, 1, 2], False), ([1, 2, 2, 3, 3, 2], False),
    ([4, 4, 3, 3, 4], False), ([2, 2, 3, 3, 3, 3], True),
]


@pytest.mark.parametrize("L,expected", CASES, ids=str)
def test_monotonous_examples(L, expected):
    eq(monotonous(list(L)), expected)


@pytest.mark.parametrize("L,expected", CASES, ids=str)
def test_v1_gives_the_same_answers(L, expected):
    eq(monotonous_v1(list(L)), expected)


def test_v1_puts_the_list_back_exactly_as_it_was():
    for L in ([1, 2, 3], [3, 2, 1], [1, 3, 2, 5], [4, 4, 4]):
        original = list(L)
        monotonous_v1(L)
        unchanged(original, L)


def test_monotonous_leaves_list_untouched_and_is_not_in_place():
    L = Spy([1, 2, 3, 4, 3])
    monotonous(L)
    check(L.writes == 0, "monotonous must not modify the list (no reverse needed!)")


def test_stops_as_soon_as_both_directions_are_broken():
    L = Spy([1, 2, 1] + [0] * 5000)
    eq(monotonous(L), False)
    fits(L.reads, 10, "list elements read")


def test_long_monotone_list_is_read_only_once():
    L = Spy(list(range(3000)))
    eq(monotonous(L), True)
    fits(L.reads, 4 * 3000 + 8, "list elements read")


def test_bonus_strictly_monotonous():
    eq(strictly_monotonous([1, 2, 3]), True)
    eq(strictly_monotonous([3, 2, 1]), True)
    eq(strictly_monotonous([5, 5]), False)
    eq(strictly_monotonous([1, 2, 2, 3]), False)
    eq(strictly_monotonous([]), True)
    eq(strictly_monotonous([8]), True)
'''

HINTS = [
    r'''
    v1: if is_sorted(L) is True you are done. Otherwise reverse the list, ask
    is_sorted again, and DON'T FORGET to reverse it back before returning.
    ''',
    r'''
    v2: while walking you only need two yes/no memories: "is everything so far
    non-decreasing?" and "is everything so far non-increasing?". Both start True.
    A pair (L[i], L[i+1]) with L[i] > L[i+1] kills the first one; a pair with
    L[i] < L[i+1] kills the second one. Equal pairs kill nothing.
    ''',
    r'''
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
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • FLAGS: boolean variables that memorise what you have seen so far. Two flags
    give you four possible states; the answer is read from the flags at the end.
  • Early exit on a COMBINED condition: stop when neither flag is alive any more.
  • Composition vs optimisation. v1 is correct and takes 3 lines thanks to your
    older exercises, but it can read 2n elements and temporarily modifies its
    input (dangerous if two programs share the list!). v2 reads at most n.

TRICKS TO KEEP
  • A property such as "increasing OR decreasing" is easier as TWO independent
    properties tracked together than as one tangled condition.
  • Test equal neighbours explicitly: [5,5,5], [5,5,2], [1,1,2] — the exam does.
    (Info-sup 2024 asked exactly this function, with these examples.)

COMPLEXITY
  • v2: at most n-1 pair comparisons, usually far fewer for non-monotone lists.
'''

TEACHER = dict(
    source="exam 2024-01 ex2 `monotonous`",
    level=3, minutes=12,
    trains="boolean flags, early exit, composing vs optimising",
    notes=r'''
Equal neighbours are the classic trap. v1 is an excellent warm-up for "reuse your own functions".
''',
)
