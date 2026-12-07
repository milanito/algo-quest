ID = 10
SLUG = "hill"
TITLE = "The hill"
CHAPTER = 2

STORY = r'''
The garden of the Library is a perfect landscape: from the gate, the path
climbs steadily, then goes down steadily. A "hill". But the storm rearranged the
paths... Which of them are still hills? And where is the summit?
'''

MISSION = r'''
A non-empty list is a HILL if it can be cut in two parts (either part may be
empty): a strictly INCREASING part followed by a strictly DECREASING part.

Write   hill(L)   which returns the summit (the highest value) if L is a hill,
and -1 otherwise. The list contains only integers >= 0. If L is empty, raise an
exception:   raise Exception("Empty list")

Examples of hills:       1 4 8 12 12 5 2  (the top can appear twice: ... 12 | 12 ...)
                         12 25 40 52      15 8 3      7      4 4
Examples of non-hills:   1 5 10 8 6 12    15 12 11 9 10 14 16    4 4 4
(So a flat PAIR such as 4 4 is a hill, but three equal values are not.)
'''

EXAMPLES = r'''
>>> hill([1, 4, 8, 12, 12, 5, 2])
12
>>> hill([12, 25, 40, 52])
52
>>> hill([15, 8, 3])
15
>>> hill([1, 5, 10, 8, 6, 12])
-1
>>> hill([15, 12, 11, 9, 10, 14, 16])
-1
>>> hill([4, 4, 4])
-1
>>> hill([])
Exception: Empty list
'''

LINK = r'''
Two loops one after the other: the first one walks UP while the list increases
(like is_sorted in ex 05), the second one checks that the rest goes DOWN
(is_sorted again, but reversed!). A pattern of consecutive phases.
'''

TEAM = r'''
Draw the shape of a hill on paper, mark the summit. Where does the first loop
stop? Where must the second loop START? Discuss the tricky case of a flat top
(12, 12) and of three equal numbers (4, 4, 4): exactly one of them is a hill.
'''

SOLO = r'''
BONUS  count_peaks(L): the number of positions i (not the first nor the last)
whose value is STRICTLY greater than both neighbours. [1,3,2,5,4] has 2 peaks.
'''

ALLOW = []

STARTER = r'''
def hill(L):
    """Summit of the hill L, or -1 if L is not a hill. Raise Exception if L is empty."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_peaks(L):
    """BONUS: number of strict local maxima that are neither first nor last."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def hill(L):
    n = len(L)
    if n == 0:
        raise Exception("Empty list")
    i = 0
    while i < n - 1 and L[i] < L[i + 1]:
        i = i + 1
    j = i + 1
    while j < n - 1 and L[j] > L[j + 1]:
        j = j + 1
    if j < n - 1:
        return -1
    return L[i]


def count_peaks(L):
    cpt = 0
    for i in range(1, len(L) - 1):
        if L[i - 1] < L[i] and L[i] > L[i + 1]:
            cpt = cpt + 1
    return cpt
'''

TESTS = r'''
hill = fn(EX, "hill")
count_peaks = fn(EX, "count_peaks")


@pytest.mark.parametrize("L,summit", [
    ([1, 4, 8, 12, 12, 5, 2], 12),
    ([12, 25, 40, 52], 52),
    ([15, 8, 3], 15),
    ([7], 7),
    ([4, 4], 4),
    ([1, 2, 2, 1], 2),
    ([1, 9, 3], 9),
    ([0, 1, 0], 1),
    ([5, 5, 4], 5),
])
def test_hills(L, summit):
    eq(hill(L), summit)


@pytest.mark.parametrize("L", [
    [1, 5, 10, 8, 6, 12],
    [15, 12, 11, 9, 10, 14, 16],
    [4, 4, 4],
    [1, 3, 2, 3],
    [3, 1, 2],
    [1, 2, 3, 3, 3, 2],
    [2, 1, 1, 0],
])
def test_not_hills(L):
    eq(hill(L), -1)


def test_empty_list_raises_exception():
    e = raises(hill, [])
    check(str(e) == "Empty list", 'the message must be exactly "Empty list", you wrote %r' % str(e))


def test_stops_as_soon_as_it_is_not_a_hill():
    L = Spy([1, 3, 2, 3] + [0] * 5000)
    eq(hill(L), -1)
    fits(L.reads, 14, "list elements read")


def test_list_is_not_modified():
    L = [1, 3, 2]
    before = list(L)
    hill(L)
    unchanged(before, L)


def test_bonus_count_peaks():
    eq(count_peaks([1, 3, 2, 5, 4]), 2)
    eq(count_peaks([1, 2, 3]), 0)
    eq(count_peaks([1, 3, 3, 1]), 0)
    eq(count_peaks([]), 0)
    eq(count_peaks([5, 1, 5, 1, 5]), 1)
    eq(count_peaks([9, 1, 2]), 0)
    eq(count_peaks([2, 1, 9]), 0)
    eq(count_peaks([9, 9, 1, 2, 9]), 0)
'''

HINTS = [
    r'''
    Two phases. Phase 1: starting from the left, climb while L[i] < L[i + 1].
    Where you stop is the summit candidate. Phase 2: from the cell AFTER the
    summit, check that the list strictly decreases until the end.
    ''',
    r'''
        i = 0
        while i < n - 1 and L[i] < L[i + 1]:
            i = i + 1                     # L[i] is the summit candidate
        j = i + 1                         # the decreasing part starts here
        while j < n - 1 and L[j] > L[j + 1]:
            j = j + 1
    After phase 2: if j reached n - 1 (the last position), everything after the
    summit was strictly decreasing. Otherwise it's not a hill.
    ''',
    r'''
    def hill(L):
        n = len(L)
        if n == 0:
            raise Exception("Empty list")
        i = 0
        while i < n - 1 and L[i] < L[i + 1]:
            i = i + 1
        j = i + 1
        while j < n - 1 and L[j] > L[j + 1]:
            j = j + 1
        if j < n - 1:
            return -1
        return L[i]
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • PHASES: two (or more) loops that continue where the previous one stopped,
    sharing the index. The code reads like the sentence "go up, then go down".
  • A loop's stop position is information: after phase 1, i IS the summit.
  • Raising an exception on an invalid input (empty list).
    (Info-sup 2022: Colline.)

TRICKS TO KEEP
  • Handle the borders by thinking about empty parts: a hill may be only
    increasing, or only decreasing. In these cases one of the loops simply does
    not move — no special case needed if you write the conditions carefully.
  • The strictness matters: `<` vs `<=` changes the answer for flat parts.
    Write the two or three tiny examples ([4,4], [4,4,4]) on paper to settle it.

COMPLEXITY
  • Each element is read at most twice: O(n).
'''

TEACHER = dict(
    source="exam 2022-01 ex1 `hill` (colline)",
    level=4, minutes=15,
    trains="phases, strict vs non strict, stop position as answer",
    notes=r'''
The exam statement is loose about flat tops. The exercise fixes the reading: one repeated top value is allowed because the decomposition increasing + decreasing may share a value ([12]+[12,5,2]).
''',
)
