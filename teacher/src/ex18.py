ID = 18
SLUG = "insertion_sort"
TITLE = "Sorting a hand of cards"
CHAPTER = 5

STORY = r'''
Ada deals you cards, one by one. You keep your hand sorted: each new card slides
in at the right place, pushing the bigger cards one step to the right. That is
all it takes to sort anything.
'''

MISSION = r'''
Write, all IN PLACE (the list is modified, nothing is returned):

  insert_sorted(L, x)     L is sorted in increasing order. Insert x so that L stays
                          sorted. You may only use append, reading and writing
                          cells (no insert method!).
  insertion_sort(L)       sort L in increasing order using insert_sorted's idea.
                          Hint: the sorted hand is the beginning of the list.
                          (You may write it with your own loops; swap from ex 06 is available.)
'''

EXAMPLES = r'''
>>> L = [1, 4, 8, 9]
>>> insert_sorted(L, 5)
>>> L
[1, 4, 5, 8, 9]
>>> L = [5, 2, 9, 1, 5, 6]
>>> insertion_sort(L)
>>> L
[1, 2, 5, 5, 6, 9]
'''

LINK = r'''
swap (ex 06) is the brick of every in-place algorithm. is_sorted (ex 05) is the
property you finally ENFORCE instead of just checking. And "shift the big ones to
the right" is the reverse of what rotate_left did in ex 06.
'''

TEAM = r'''
Sort [4, 3, 1, 2] with cards on the table, one move at a time, and count the
moves. Then do it again on [1, 2, 3, 4]. Which input is the best case, which is
the worst? Predict the number of comparisons before you code.
'''

SOLO = r'''
BONUS  insertion_sort_count(L): sort L like insertion_sort and RETURN the number
of times an element was moved to the right (the "inversions" of the list).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 swap from exercise 6
swap = previous(6, "swap")


def insert_sorted(L, x):
    """L is sorted: insert x in place so L stays sorted. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def insertion_sort(L):
    """Sort L in place, increasing order. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def insertion_sort_count(L):
    """BONUS: sort L in place and return the number of right-shifts done."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

swap = previous(6, "swap")


def insert_sorted(L, x):
    L.append(x)
    i = len(L) - 1
    while i > 0 and L[i - 1] > x:
        L[i] = L[i - 1]
        i = i - 1
    L[i] = x


def insertion_sort(L):
    for i in range(1, len(L)):
        j = i
        while j > 0 and L[j - 1] > L[j]:
            swap(L, j - 1, j)
            j = j - 1


def insertion_sort_count(L):
    count = 0
    for i in range(1, len(L)):
        x = L[i]
        j = i
        while j > 0 and L[j - 1] > x:
            L[j] = L[j - 1]
            j = j - 1
            count = count + 1
        L[j] = x
    return count
'''

TESTS = r'''
import random

insert_sorted = fn(EX, "insert_sorted")
insertion_sort = fn(EX, "insertion_sort")
insertion_sort_count = fn(EX, "insertion_sort_count")


@pytest.mark.parametrize("L,x,expected", [
    ([], 5, [5]),
    ([1, 4, 8, 9], 5, [1, 4, 5, 8, 9]),
    ([1, 4, 8, 9], 0, [0, 1, 4, 8, 9]),
    ([1, 4, 8, 9], 10, [1, 4, 8, 9, 10]),
    ([2, 2, 2], 2, [2, 2, 2, 2]),
    ([1, 3], 3, [1, 3, 3]),
])
def test_insert_sorted(L, x, expected):
    is_none(insert_sorted(L, x))
    eq(L, expected, what="list after")


def test_insert_in_place_keeps_same_list_object():
    L = [1, 5]
    same = L
    insert_sorted(L, 3)
    check(same is L and L == [1, 3, 5], "insert_sorted must modify the list it receives")


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [1, 2], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5],
])
def test_insertion_sort_small(L):
    expected = sorted(L)
    is_none(insertion_sort(L))
    eq(L, expected, what="list after")


def test_insertion_sort_random():
    rnd = random.Random(11)
    for _ in range(60):
        L = [rnd.randint(-20, 20) for _ in range(rnd.randint(0, 40))]
        expected = sorted(L)
        insertion_sort(L)
        eq(L, expected, what="list after")


def test_best_case_is_linear():
    L, c = counted(list(range(2000)))
    insertion_sort(L)
    fits(c.n, 4 * 2000, "comparisons on an already sorted list")


def test_worst_case_is_quadratic_but_bounded():
    n = 300
    L, c = counted(list(range(n, 0, -1)))
    insertion_sort(L)
    eq(plain(L), list(range(1, n + 1)))
    fits(c.n, n * n, "comparisons on a reversed list")


def test_bonus_count_shifts():
    eq(insertion_sort_count([1, 2, 3]), 0)
    eq(insertion_sort_count([3, 2, 1]), 3)
    L = [2, 4, 1, 3]
    eq(insertion_sort_count(L), 3)
    eq(L, [1, 2, 3, 4], what="list after")

def test_no_library_sort():
    for name in ("insert_sorted", "insertion_sort", "insertion_sort_count"):
        bad = calls_in(EX, name) & {"sorted", "sort", "min", "max"}
        check(not bad, "%s must not call %s(): the whole point is to write the sort yourself" % (name, sorted(bad)[0] if bad else ""))
'''

HINTS = [
    r'''
    insert_sorted: append x at the END, then let it travel to the left: while the
    cell on its left is BIGGER than x, move that bigger value one step to the right.
    ''',
    r'''
    insertion_sort: for i from 1 to the end, L[0..i-1] is already sorted. Slide the
    cell L[i] left (with swap, or by shifting) until the cell before it is not bigger.
        for i in range(1, len(L)):
            j = i
            while j > 0 and L[j - 1] > L[j]:
                swap(L, j - 1, j)
                j = j - 1
    ''',
    r'''
    def insert_sorted(L, x):
        L.append(x)
        i = len(L) - 1
        while i > 0 and L[i - 1] > x:
            L[i] = L[i - 1]
            i = i - 1
        L[i] = x

    def insertion_sort(L):
        for i in range(1, len(L)):
            j = i
            while j > 0 and L[j - 1] > L[j]:
                swap(L, j - 1, j)
                j = j - 1
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • INVARIANT: after step i, the first i+1 cells are sorted. You never "check"
    that: it is true by construction. Writing the invariant in a comment is the
    best way to get a sorting loop right.
  • In-place work: nothing returned, the same list is modified.
  • Loop condition order: `j > 0 and L[j-1] > L[j]`. If you invert the two
    tests, L[-1] is read when j = 0 (silent bug, see ex 09).

TRICKS TO KEEP
  • Best case (already sorted): n-1 comparisons, O(n). Worst case (reversed):
    n(n-1)/2, O(n²). On "almost sorted" data insertion sort is excellent.

COMPLEXITY
  • Time O(n²) worst case, O(n) best; memory O(1) extra.
'''

TEACHER = dict(
    source="classic; Info-sup sorting questions",
    level=4, minutes=18,
    trains="invariant, in-place, best/worst case",
    notes=r'''
Tests count comparisons through the Cmp wrapper: both while-conditions orderings are fine as long as they use only <, >, <=, >=.
''',
)
