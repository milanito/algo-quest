ID = 36
SLUG = "grand_median"
TITLE = "The Grand Median"
CHAPTER = 8

STORY = r'''
The final door of the Great Library. Two ancient catalogues, each perfectly sorted,
hold billions of entries. The guardian asks one question: "What is the MEDIAN of all
the entries together?" You may not merge them: reading all the entries would take a
thousand years. Only one trick opens the door — the one you learned in the Fast
Corridor, used in a way nobody expects.
'''

MISSION = r'''
A and B are two sorted lists (increasing, duplicates allowed, either may be empty).

  median_slow(A, B)       (lower_median, upper_median) of the union, using merge (ex 21).
                          For an odd total both are the same middle value; for an even
                          total they are the two middle values. Raise Exception("no elements")
                          if both lists are empty.
  kth_of_two(A, B, k)     the element of rank k (k = 0 is the smallest, 0 <= k < len(A) + len(B)) of the union,
                          WITHOUT building it: at most about 4 x log2(len(A) + len(B)) + 20
                          reads of A and B in total (a Spy is watching!).
  median_two(A, B)        the same pair as median_slow, using kth_of_two twice.
'''

EXAMPLES = r'''
>>> median_slow([1, 3, 5], [2, 4, 6, 8])
(4, 4)
>>> median_slow([1, 2], [3, 4])
(2, 3)
>>> kth_of_two([1, 3, 5], [2, 4, 6, 8], 0)
1
>>> kth_of_two([1, 3, 5], [2, 4, 6, 8], 6)
8
>>> median_two([1, 2], [3, 4])
(2, 3)
'''

LINK = r'''
Everything meets here: merge (ex 21) gives the slow solution, binary search (ex 20) gives
the logarithmic one, and the partition idea (ex 23) says "split the data so that
everything left is below everything right". You will binary search on HOW MANY elements
to take from A.
'''

TEAM = r'''
Take k + 1 smallest elements of the union: some i of them come from A, the other j = k + 1 - i
from B. What two inequalities must hold at the border for the choice of i to be right
(A[i-1] <= B[j] and B[j-1] <= A[i])? If A[i] < B[j-1], should i be bigger or smaller?
Draw A and B as two bars with a cut each, and decide the direction of the binary search.
Take your time: this is the hardest problem of the quest.
'''

SOLO = r'''
BONUS  percentile_two(A, B, p): the element of rank (total - 1) * p // 100 of the union
(p between 0 and 100), using kth_of_two. Raise Exception("no elements") if both are empty.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your merge from exercise 21
merge = previous(21, "merge")


def median_slow(A, B):
    """(lower median, upper median) of the union, with merge. Raise if empty."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kth_of_two(A, B, k):
    """Element of rank k (0 = smallest) of the union of the sorted lists A and B."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def median_two(A, B):
    """Same as median_slow, but logarithmic."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def percentile_two(A, B, p):
    """BONUS: element of rank (total - 1) * p // 100 of the union."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

merge = previous(21, "merge")


def median_slow(A, B):
    M = merge(A, B)
    if len(M) == 0:
        raise Exception("no elements")
    return (M[(len(M) - 1) // 2], M[len(M) // 2])


def kth_of_two(A, B, k):
    m = len(A)
    n = len(B)
    need = k + 1
    lo = need - n
    if lo < 0:
        lo = 0
    hi = need
    if m < hi:
        hi = m
    while lo < hi:
        i = (lo + hi) // 2
        j = need - i
        if A[i] < B[j - 1]:
            lo = i + 1
        else:
            hi = i
    i = lo
    j = need - i
    if i == 0:
        return B[j - 1]
    if j == 0:
        return A[i - 1]
    if A[i - 1] > B[j - 1]:
        return A[i - 1]
    return B[j - 1]


def median_two(A, B):
    total = len(A) + len(B)
    if total == 0:
        raise Exception("no elements")
    return (kth_of_two(A, B, (total - 1) // 2), kth_of_two(A, B, total // 2))


def percentile_two(A, B, p):
    total = len(A) + len(B)
    if total == 0:
        raise Exception("no elements")
    return kth_of_two(A, B, (total - 1) * p // 100)
'''

TESTS = r'''
import random

median_slow = fn(EX, "median_slow")
kth_of_two = fn(EX, "kth_of_two")
median_two = fn(EX, "median_two")
percentile_two = fn(EX, "percentile_two")


def ref(A, B):
    M = sorted(A + B)
    return (M[(len(M) - 1) // 2], M[len(M) // 2])


def test_median_slow_examples():
    eq(median_slow([1, 3, 5], [2, 4, 6, 8]), (4, 4))
    eq(median_slow([1, 2], [3, 4]), (2, 3))
    eq(median_slow([], [7]), (7, 7))
    eq(median_slow([5], []), (5, 5))
    eq(median_slow([2, 2], [2, 2]), (2, 2))


def test_median_slow_empty_raises():
    e = raises(median_slow, [], [])
    check(str(e) == "no elements", 'the message must be exactly "no elements", you wrote %r' % str(e))


def test_median_slow_keeps_inputs():
    A, B = [1, 5], [2]
    median_slow(A, B)
    unchanged([1, 5], A)
    unchanged([2], B)


def test_kth_examples():
    A, B = [1, 3, 5], [2, 4, 6, 8]
    M = sorted(A + B)
    for k in range(len(M)):
        eq(kth_of_two(A, B, k), M[k])


def test_kth_with_an_empty_list():
    eq(kth_of_two([], [4, 5, 6], 2), 6)
    eq(kth_of_two([4, 5, 6], [], 0), 4)


def test_kth_disjoint_lists():
    A = [1, 2, 3]
    B = [10, 11, 12, 13]
    M = sorted(A + B)
    for k in range(len(M)):
        eq(kth_of_two(A, B, k), M[k])
        eq(kth_of_two(B, A, k), M[k])


def test_kth_with_duplicates():
    A = [1, 1, 2, 2, 3]
    B = [1, 2, 2, 2]
    M = sorted(A + B)
    for k in range(len(M)):
        eq(kth_of_two(A, B, k), M[k])


def test_kth_random():
    rnd = random.Random(36)
    for _ in range(300):
        A = sorted(rnd.randint(0, 15) for _ in range(rnd.randint(0, 9)))
        B = sorted(rnd.randint(0, 15) for _ in range(rnd.randint(0, 9)))
        M = sorted(A + B)
        if not M:
            continue
        k = rnd.randrange(len(M))
        eq(kth_of_two(list(A), list(B), k), M[k])


def test_kth_is_logarithmic():
    n = 1 << 16
    A = Spy(list(range(0, 2 * n, 2)))
    B = Spy(list(range(1, 2 * n, 2)))
    eq(kth_of_two(A, B, n), n)
    fits(A.reads + B.reads, 4 * 17 + 20, "list elements read")


def test_kth_is_logarithmic_unbalanced():
    A = Spy(list(range(100000)))
    B = Spy([50000, 50001])
    kth_of_two(A, B, 60000)
    fits(A.reads + B.reads, 4 * 17 + 20, "list elements read")


def test_median_two():
    eq(median_two([1, 3, 5], [2, 4, 6, 8]), (4, 4))
    eq(median_two([1, 2], [3, 4]), (2, 3))
    eq(median_two([], [7]), (7, 7))
    eq(median_two([2, 2], [2, 2]), (2, 2))


def test_median_two_random_against_reference():
    rnd = random.Random(7)
    for _ in range(200):
        A = sorted(rnd.randint(0, 20) for _ in range(rnd.randint(0, 10)))
        B = sorted(rnd.randint(0, 20) for _ in range(rnd.randint(0, 10)))
        if A or B:
            eq(median_two(list(A), list(B)), ref(A, B))


def test_median_two_empty_raises():
    e = raises(median_two, [], [])
    check(str(e) == "no elements", 'the message must be exactly "no elements", you wrote %r' % str(e))


def test_median_two_huge():
    A = Spy(list(range(0, 3 * 10 ** 5, 3)))
    B = Spy(list(range(1, 3 * 10 ** 5, 3)))
    got = median_two(A, B)
    eq(got, ref(A.plain(), B.plain()))
    fits(A.reads + B.reads, 2 * (4 * 19 + 20), "list elements read")


def test_bonus_percentile():
    A, B = [1, 3, 5, 7], [2, 4, 6, 8]
    eq(percentile_two(A, B, 0), 1)
    eq(percentile_two(A, B, 100), 8)
    eq(percentile_two(A, B, 50), 4)
    e = raises(percentile_two, [], [], 50)
    check(str(e) == "no elements", 'the message must be exactly "no elements", you wrote %r' % str(e))
'''

HINTS = [
    r'''
    median_slow: merge the lists, then read the middle cell(s). Total t: positions
    (t - 1) // 2 and t // 2.
    kth_of_two: you want the k + 1 smallest elements. They are made of the first i elements
    of A and the first j = k + 1 - i elements of B, for a unique i. Instead of searching
    the VALUE, binary search this NUMBER i.
    ''',
    r'''
    The range of i: at least max(0, k + 1 - len(B)) (B cannot give more than its size),
    at most min(k + 1, len(A)). Test the middle i (j = k + 1 - i): if A[i] < B[j - 1], then
    A[i] is among the first k + 1 elements, so i is TOO SMALL: lo = i + 1; otherwise hi = i.
    After the loop, the answer is the LARGEST of the two border elements A[i-1] and B[j-1]
    (ignore the one that does not exist when i = 0 or j = 0).
    ''',
    r'''
    def kth_of_two(A, B, k):
        m = len(A)
        n = len(B)
        need = k + 1
        lo = need - n
        if lo < 0:
            lo = 0
        hi = need
        if m < hi:
            hi = m
        while lo < hi:
            i = (lo + hi) // 2
            j = need - i
            if A[i] < B[j - 1]:
                lo = i + 1
            else:
                hi = i
        i = lo
        j = need - i
        if i == 0:
            return B[j - 1]
        if j == 0:
            return A[i - 1]
        if A[i - 1] > B[j - 1]:
            return A[i - 1]
        return B[j - 1]
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • BINARY SEARCH ON AN ANSWER THAT IS NOT A VALUE: you searched the NUMBER of elements to
    take from A. Whenever a yes/no test is monotone, the dichotomy of ex 20 applies.
  • Two SORTED structures cooperating: each comparison discards a whole chunk of one of them.
  • Handling a thicket of border cases (empty list, i = 0, j = 0, i = len(A), duplicates)
    with a clean range [lo, hi] instead of case-by-case code.
  • You can now compare THREE ways to get the same answer: merge (O(n)), counting or sorting,
    and the logarithmic partition trick.

TRICKS TO KEEP
  • Reduce the problem to "find the cut": a cut in A and the matching cut in B such that
    everything left of the cuts is <= everything right of them.
  • Prove the invariant before the code: the answer i is always in [lo, hi].
  • Test with the extremes first: empty list, disjoint lists, duplicates everywhere.

COMPLEXITY
  • merge version: O(m + n). Dichotomy: O(log(min(m, n))) comparisons.

CONGRATULATIONS, Grand Master of Algoria — the Library is yours.
'''

TEACHER = dict(
    source="classic (median of two sorted arrays) — final boss",
    level=9, minutes=45,
    trains="dichotomy on an index, border cases, reduction to a cut",
    notes=r'''
Almost impossible in a first-year setting by design: the point is the journey. The tests accept any correct logarithmic method (reads budget ~4 log n + 20).
''',
)
