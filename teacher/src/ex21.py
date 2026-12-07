ID = 21
SLUG = "merge"
TITLE = "Zipping two shelves"
CHAPTER = 6

STORY = r'''
Two librarians each bring a perfectly sorted trolley of books. Ada asks you to
merge them into ONE sorted shelf, without ever re-sorting anything: just look at
the two front books and take the smaller.
'''

MISSION = r'''
Write:

  merge(A, B)         A and B are sorted (increasing). Return a NEW sorted list
                      containing all elements of A and B. A and B are not modified.
                      Exactly len(A) + len(B) appends, and every element of A and
                      B is compared a limited number of times (no re-sorting!).
  merge_unique(A, B)  same, but a value present in both lists is kept
                      only ONCE in the result. A and B have no duplicates inside.
  common(A, B)        the sorted list of values present in BOTH lists
                      (A and B sorted, no duplicates inside).
'''

EXAMPLES = r'''
>>> merge([1, 4, 9], [2, 3, 10, 11])
[1, 2, 3, 4, 9, 10, 11]
>>> merge([], [5])
[5]
>>> merge_unique([1, 4, 9], [4, 5, 9])
[1, 4, 5, 9]
>>> common([1, 4, 9], [4, 5, 9])
[4, 9]
'''

LINK = r'''
Two pointers again (ex 11), but this time one pointer per list. Your merge will be
the heart of merge sort in ex 22.
'''

TEAM = r'''
Two persons each hold a sorted list of cards and play merge face to face: who
compares what, who puts the card on the table? Write the three situations of the
loop (A empty, B empty, both alive) and discuss which loop structure handles all of them.
'''

SOLO = r'''
BONUS  merge_three(A, B, C): merge three sorted lists with at most
2 x total comparisons, using your own merge twice.
'''

ALLOW = []

STARTER = r'''
def merge(A, B):
    """New sorted list with all elements of the sorted lists A and B."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def merge_unique(A, B):
    """Merge, keeping a value only once if it occurs in both lists."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def common(A, B):
    """Sorted list of the values that are in both A and B."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def merge_three(A, B, C):
    """BONUS: merge of three sorted lists."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def merge(A, B):
    result = []
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] <= B[j]:
            result.append(A[i])
            i = i + 1
        else:
            result.append(B[j])
            j = j + 1
    while i < len(A):
        result.append(A[i])
        i = i + 1
    while j < len(B):
        result.append(B[j])
        j = j + 1
    return result


def merge_unique(A, B):
    result = []
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            result.append(A[i])
            i = i + 1
        elif A[i] > B[j]:
            result.append(B[j])
            j = j + 1
        else:
            result.append(A[i])
            i = i + 1
            j = j + 1
    while i < len(A):
        result.append(A[i])
        i = i + 1
    while j < len(B):
        result.append(B[j])
        j = j + 1
    return result


def common(A, B):
    result = []
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            i = i + 1
        elif A[i] > B[j]:
            j = j + 1
        else:
            result.append(A[i])
            i = i + 1
            j = j + 1
    return result


def merge_three(A, B, C):
    return merge(merge(A, B), C)
'''

TESTS = r'''
import random

merge = fn(EX, "merge")
merge_unique = fn(EX, "merge_unique")
common = fn(EX, "common")
merge_three = fn(EX, "merge_three")


@pytest.mark.parametrize("A,B", [
    ([1, 4, 9], [2, 3, 10, 11]), ([], []), ([], [5]), ([5], []), ([1, 2], [3, 4]), ([3, 4], [1, 2]),
    ([1, 1, 2], [1, 3]), ([2, 2], [2, 2]),
])
def test_merge(A, B):
    eq(merge(list(A), list(B)), sorted(A + B))


def test_merge_inputs_unchanged_and_new_list():
    A, B = [1, 5], [2, 6]
    R = merge(A, B)
    unchanged([1, 5], A)
    unchanged([2, 6], B)
    check(R is not A and R is not B, "merge must return a NEW list")


def test_merge_is_linear():
    n = 5000
    A, ca = counted(list(range(0, 2 * n, 2)))
    B, cb = counted(list(range(1, 2 * n, 2)))
    cb.n = 0
    R = merge(A, B)
    eq(plain(R), list(range(2 * n)))
    fits(ca.n + cb.n, 3 * 2 * n, "comparisons")


def test_merge_random():
    rnd = random.Random(17)
    for _ in range(80):
        A = sorted(rnd.randint(0, 30) for _ in range(rnd.randint(0, 15)))
        B = sorted(rnd.randint(0, 30) for _ in range(rnd.randint(0, 15)))
        eq(merge(list(A), list(B)), sorted(A + B))


def test_merge_unique():
    eq(merge_unique([1, 4, 9], [4, 5, 9]), [1, 4, 5, 9])
    eq(merge_unique([], [1, 2]), [1, 2])
    eq(merge_unique([1, 2], [1, 2]), [1, 2])
    eq(merge_unique([], []), [])
    eq(merge_unique([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6])


def test_common():
    eq(common([1, 4, 9], [4, 5, 9]), [4, 9])
    eq(common([1, 2], [3, 4]), [])
    eq(common([], [1]), [])
    eq(common([1, 4, 9], [4, 5]), [4])
    eq(common([4, 5], [1, 4, 9]), [4])
    eq(common([1, 2, 3], [3]), [3])
    eq(common([1, 2, 3], [1, 2, 3]), [1, 2, 3])
    n = 20000
    eq(len(common(list(range(0, n, 2)), list(range(0, n, 3)))), len(range(0, n, 6)))


def test_bonus_merge_three():
    eq(merge_three([1, 4], [2, 5], [0, 3, 6]), [0, 1, 2, 3, 4, 5, 6])
    eq(merge_three([], [], []), [])
    eq(merge_three([1], [], [0]), [0, 1])
def test_common_and_merge_unique_are_linear():
    n = 3000
    for f in (common, merge_unique):
        A = Spy(list(range(0, 2 * n, 2)))
        B = Spy(list(range(0, 3 * n, 3)))
        size = len(A) + len(B)  # measured BEFORE the call (a student who pops would empty the lists)
        f(A, B)
        fits(A.reads + B.reads + A.pops + B.pops, 8 * size, "list elements read by %s (lists of %d + %d cells)" % (f.__name__, n, n))

def test_long_tails():
    eq(merge([1], [2, 3, 4, 5]), [1, 2, 3, 4, 5])
    eq(merge([2, 3, 4, 5], [1]), [1, 2, 3, 4, 5])
    eq(merge_unique([1], [1, 2, 3, 4]), [1, 2, 3, 4])
    eq(merge_unique([1, 2, 3, 4], [4]), [1, 2, 3, 4])
    eq(merge_unique([1, 2, 3, 4], [0]), [0, 1, 2, 3, 4])
    eq(merge_unique([5], [1, 2, 3, 5, 7, 8]), [1, 2, 3, 5, 7, 8])
    eq(common([1, 2, 3, 4], [4]), [4])
    eq(common([4], [1, 2, 3, 4]), [4])

def test_equal_values_followed_by_more_values():
    eq(merge_unique([1, 2, 3], [1, 5]), [1, 2, 3, 5])
    eq(merge_unique([1, 5], [1, 2, 3]), [1, 2, 3, 5])

'''

HINTS = [
    r'''
    Keep one index per list (i in A, j in B). While BOTH lists still have elements,
    append the smaller front element to the result and advance ITS index.
    ''',
    r'''
    When the first loop stops, at least one list is exhausted. The other one may
    still have elements: copy them all (two more loops, only one of them will run).
    For merge_unique and common, a THIRD case appears in the comparison:
    A[i] == B[j]. What do you do with it?
    ''',
    r'''
    def merge(A, B):
        result = []
        i = 0
        j = 0
        while i < len(A) and j < len(B):
            if A[i] <= B[j]:
                result.append(A[i])
                i = i + 1
            else:
                result.append(B[j])
                j = j + 1
        while i < len(A):
            result.append(A[i])
            i = i + 1
        while j < len(B):
            result.append(B[j])
            j = j + 1
        return result
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • TWO POINTERS on TWO lists. At each turn exactly one pointer moves, so the
    total number of turns is at most len(A) + len(B).
  • The three-loop shape: "while both", then "drain A", then "drain B".
  • Using the sortedness: you never look back, never search.

TRICKS TO KEEP
  • Use <= (not <) in merge so equal elements from A go first: this makes the
    merge STABLE, a property that matters when sorting records.
  • common() shows the same skeleton can compute intersections: only the action in
    each branch changes (< advance i, > advance j, == record and advance both).

COMPLEXITY
  • O(len(A) + len(B)) time and memory for the result.
'''

TEACHER = dict(
    source="classic; Info-sup merge exercises",
    level=4, minutes=18,
    trains="two pointers on two lists, three-loop skeleton, stability",
    notes=r'''
Needed for merge sort (ex 22). Students often forget one of the draining loops; tests have empty lists on both sides.
''',
)
