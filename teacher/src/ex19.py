ID = 19
SLUG = "selection_sort"
TITLE = "The lazy mover"
CHAPTER = 5

STORY = r'''
Moving books is tiring for Ada's old back. "Find the right book first, THEN move
it. Each book must travel at most once." Can you sort a shelf with the fewest
possible moves?
'''

MISSION = r'''
Write, IN PLACE (return nothing):

  index_of_min(L, start)    the index of the smallest value of L[start..end]
                            (the first one on a tie). start < len(L).
  selection_sort(L)         for each position i from the left, put the smallest of
                            the remaining elements there, using ONE swap per
                            position at most. No more than len(L) - 1 swaps. Always scan the whole rest of
                            the list to look for the minimum (n(n-1)/2 comparisons, even
                            if the list is already sorted: that is the cost profile of
                            this algorithm).
'''

EXAMPLES = r'''
>>> index_of_min([5, 3, 8, 3], 1)
1
>>> L = [5, 2, 9, 1, 5, 6]
>>> selection_sort(L)
>>> L
[1, 2, 5, 5, 6, 9]
'''

LINK = r'''
index_of_min is min_max_positions (ex 04) limited to a part of the list. swap
(ex 06) is again your tool. And you can compare with insertion sort (ex 18): same
result, a very different cost profile.
'''

TEAM = r'''
Sort [3, 1, 2, 4] by hand with each algorithm (insertion vs selection). Count
comparisons AND moves. In which situation is selection sort the better choice?
One person defends each algorithm for 1 minute.
'''

SOLO = r'''
BONUS  selection_sort_max(L): the "mirror" version that builds the sorted part from
the RIGHT by moving the biggest element to the end at each step.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

swap = previous(6, "swap")


def index_of_min(L, start):
    """Index of the smallest value in L[start:], first one on a tie."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def selection_sort(L):
    """Sort L in place with at most len(L) - 1 swaps."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def selection_sort_max(L):
    """BONUS: same but building from the right (biggest to the end)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

swap = previous(6, "swap")


def index_of_min(L, start):
    best = start
    for i in range(start + 1, len(L)):
        if L[i] < L[best]:
            best = i
    return best


def selection_sort(L):
    for i in range(len(L) - 1):
        m = index_of_min(L, i)
        if m != i:
            swap(L, i, m)


def selection_sort_max(L):
    for end in range(len(L) - 1, 0, -1):
        best = 0
        for i in range(1, end + 1):
            if L[i] > L[best]:
                best = i
        if best != end:
            swap(L, best, end)
'''

TESTS = r'''
import random

index_of_min = fn(EX, "index_of_min")
selection_sort = fn(EX, "selection_sort")
selection_sort_max = fn(EX, "selection_sort_max")


@pytest.mark.parametrize("L,start,expected", [
    ([5, 3, 8, 3], 0, 1),
    ([5, 3, 8, 3], 1, 1),
    ([5, 3, 8, 3], 2, 3),
    ([5, 3, 8, 3], 3, 3),
    ([7], 0, 0),
    ([2, 2, 2], 0, 0),
    ([9, 8, 7, 6], 1, 3),
])
def test_index_of_min(L, start, expected):
    eq(index_of_min(L, start), expected)


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5],
])
def test_selection_sort_small(L):
    expected = sorted(L)
    is_none(selection_sort(L))
    eq(L, expected, what="list after")


def test_selection_sort_random():
    rnd = random.Random(21)
    for _ in range(60):
        L = [rnd.randint(-30, 30) for _ in range(rnd.randint(0, 40))]
        expected = sorted(L)
        selection_sort(L)
        eq(L, expected, what="list after")


def test_at_most_n_minus_one_swaps():
    rnd = random.Random(4)
    n = 200
    values = list(range(n))
    rnd.shuffle(values)
    L = Spy(values)
    selection_sort(L)
    check(L.plain() == list(range(n)), "the list is not sorted at the end (n = %d): fix correctness first, this test is about the number of writes" % n)
    fits(L.writes, 2 * (n - 1), "cell writes for n = %d (one swap writes 2 cells; at most n - 1 swaps are allowed: do not swap when the minimum is already in place)" % n)


def test_quadratic_comparisons_even_when_sorted():
    n = 100
    L, c = counted(list(range(n)))
    selection_sort(L)
    check(c.n >= n * (n - 1) // 4, "selection sort always scans the rest of the list: n(n-1)/2 comparisons even if sorted")


def test_bonus_selection_sort_max():
    rnd = random.Random(9)
    for _ in range(30):
        L = [rnd.randint(0, 25) for _ in range(rnd.randint(0, 30))]
        expected = sorted(L)
        selection_sort_max(L)
        eq(L, expected, what="list after")
'''

HINTS = [
    r'''
    index_of_min: remember the best index so far (start with `start`), look at
    every later cell, replace the best only if the new value is STRICTLY smaller.
    ''',
    r'''
    selection_sort: for i in range(len(L) - 1): find the index m of the minimum of
    L[i..end]; if m is not i, swap(L, i, m). After step i the first i+1 cells are
    final: they will never move again.
    ''',
    r'''
    def index_of_min(L, start):
        best = start
        for i in range(start + 1, len(L)):
            if L[i] < L[best]:
                best = i
        return best

    def selection_sort(L):
        for i in range(len(L) - 1):
            m = index_of_min(L, i)
            if m != i:
                swap(L, i, m)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • A second invariant: after step i, the first i+1 cells hold the i+1 smallest
    values IN THEIR FINAL PLACE.
  • Reusing a "search" brick (index_of_min) inside a "build" algorithm.
  • Different cost profiles: selection sort ALWAYS does n(n-1)/2 comparisons but at
    most n-1 swaps; insertion sort adapts to the input but moves a lot.

TRICKS TO KEEP
  • If writing is expensive (flash memory, a heavy book to carry), selection
    sort is the right quadratic sort. If the data is almost sorted, insertion.
  • Skip useless swaps (m == i): free and cleaner.

COMPLEXITY
  • Time Θ(n²) comparisons in all cases; O(n) swaps.

NEXT: both are O(n²). Is it possible to sort faster? Chapter 6 says yes.
'''

TEACHER = dict(
    source="classic; Info-sup sorting questions",
    level=4, minutes=15,
    trains="invariant, comparison of sorts, searching a minimum in a range",
    notes=r'''
Pair with ex 18 in the debrief of the group: the comparison table (comparisons vs swaps, best/worst case) is the take-away.
''',
)
