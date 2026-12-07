ID = 23
SLUG = "partition"
TITLE = "Left of the line, right of the line"
CHAPTER = 6

STORY = r'''
Ada draws a chalk line on the floor with one special book, the PIVOT. "Everyone
smaller than the pivot goes to the left of the line, everyone bigger to the
right. Don't use any extra room: shuffle the books where they stand."
'''

MISSION = r'''
Write, IN PLACE:

  partition(L, pivot_value)   rearrange L so that all the elements < pivot_value come
                              first, then those == pivot_value, then those > pivot_value
                              (the Dutch flag problem: three zones).
                              Return the pair (i, j): L[0..i-1] < pivot, L[i..j-1] ==
                              pivot, L[j..end] > pivot. ONE pass, no new list.
  quick_sort(L)               sort L in place: choose the middle element's value as pivot,
                              partition, then sort the left zone and the right zone
                              recursively. Returns None.
                              (quick_sort needs a helper that works on a RANGE [lo, hi[ of the list: write a
                              second partition function with extra parameters lo and hi.
                              Use the 3 zones: a 2-zone partition recurses too deep when
                              many values are equal.)
'''

EXAMPLES = r'''
>>> L = [5, 1, 5, 9, 2, 5, 7]
>>> partition(L, 5)
(2, 5)
>>> L          # one possible result
[1, 2, 5, 5, 5, 9, 7]
>>> L = [5, 2, 9, 1, 5, 6]
>>> quick_sort(L)
>>> L
[1, 2, 5, 5, 6, 9]
'''

LINK = r'''
swap (ex 06) does the moving. The "three zones" idea extends the histogram (ex 12)
with positions. And quick_sort is merge_sort's cousin: instead of splitting
blindly and merging carefully, it splits carefully and needs no merge.
'''

TEAM = r'''
Draw the list as three coloured zones (smaller / equal / bigger) plus a fourth
"not yet looked at" zone. At each step you inspect the first not-yet-looked cell:
what do you do for each of the 3 cases? Where are the boundaries after each case?
Four people, four borders: act it out.
'''

SOLO = r'''
BONUS  kth_smallest(L, k): the k-th smallest element (k = 0 is the minimum) WITHOUT
fully sorting: partition, then continue only in the zone that contains position k
(quickselect). L may be modified.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 swap from exercise 6
swap = previous(6, "swap")


def partition(L, pivot_value):
    """Dutch flag, in place. Return (i, j) delimiting the zone equal to pivot_value."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def quick_sort(L):
    """Sort L in place with the partition idea. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kth_smallest(L, k):
    """BONUS: the k-th smallest element of L (k = 0 is the minimum)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

swap = previous(6, "swap")


def _partition_range(L, lo, hi, pivot_value):
    i = lo
    j = lo
    k = hi
    while j < k:
        if L[j] < pivot_value:
            swap(L, i, j)
            i = i + 1
            j = j + 1
        elif L[j] > pivot_value:
            k = k - 1
            swap(L, j, k)
        else:
            j = j + 1
    return (i, j)


def partition(L, pivot_value):
    return _partition_range(L, 0, len(L), pivot_value)


def _quick(L, lo, hi):
    if hi - lo <= 1:
        return
    pivot_value = L[(lo + hi) // 2]
    (i, j) = _partition_range(L, lo, hi, pivot_value)
    _quick(L, lo, i)
    _quick(L, j, hi)


def quick_sort(L):
    _quick(L, 0, len(L))


def kth_smallest(L, k):
    lo = 0
    hi = len(L)
    while True:
        pivot_value = L[(lo + hi) // 2]
        (i, j) = _partition_range(L, lo, hi, pivot_value)
        if k < i:
            hi = i
        elif k >= j:
            lo = j
        else:
            return pivot_value
'''

TESTS = r'''
import random

partition = fn(EX, "partition")
quick_sort = fn(EX, "quick_sort")
kth_smallest = fn(EX, "kth_smallest")


def check_partition(original, pivot):
    try:
        return _check_partition(original, pivot)
    except AssertionError as e:
        raise AssertionError("partition(%s, %s) did not give a valid result:\n   %s" % (original, pivot, str(e).replace("\n", "\n   ")))


def _check_partition(original, pivot):
    L = list(original)
    result = partition(L, pivot)
    check(isinstance(result, tuple) and len(result) == 2, "partition must return a pair (i, j)")
    i, j = result
    eq(sorted(L), sorted(original), "partition must keep the same elements")
    check(0 <= i <= j <= len(L), "need 0 <= i <= j <= len(L), got (%d, %d)" % (i, j))
    for k in range(0, i):
        check(L[k] < pivot, "cells before i must be < pivot, but L[%d] = %s" % (k, L[k]))
    for k in range(i, j):
        check(L[k] == pivot, "cells from i to j-1 must be == pivot, but L[%d] = %s" % (k, L[k]))
    for k in range(j, len(L)):
        check(L[k] > pivot, "cells from j on must be > pivot, but L[%d] = %s" % (k, L[k]))
    return (i, j)


def test_partition_example():
    eq(check_partition([5, 1, 5, 9, 2, 5, 7], 5), (2, 5))


@pytest.mark.parametrize("L,p", [
    ([], 3), ([3], 3), ([1], 3), ([9], 3), ([3, 3, 3], 3), ([1, 2, 3], 5), ([7, 8, 9], 1),
    ([9, 8, 7, 1, 2, 3], 5), ([4, 1, 4, 1], 4),
])
def test_partition_cases(L, p):
    check_partition(L, p)


def test_partition_random():
    rnd = random.Random(23)
    for _ in range(100):
        L = [rnd.randint(0, 8) for _ in range(rnd.randint(0, 25))]
        check_partition(L, rnd.randint(0, 9))


def test_partition_one_pass():
    n = 3000
    L = Spy([i % 7 for i in range(n)])
    partition(L, 3)
    fits(L.reads, 6 * n, "list elements read")


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5],
])
def test_quick_sort_small(L):
    expected = sorted(L)
    is_none(quick_sort(L))
    eq(L, expected, what="list after")


def test_quick_sort_random():
    rnd = random.Random(3)
    for _ in range(40):
        L = [rnd.randint(-40, 40) for _ in range(rnd.randint(0, 60))]
        expected = sorted(L)
        quick_sort(L)
        eq(L, expected, what="list after")


def test_quick_sort_on_sorted_input_stays_fast():
    n = 400
    L = list(range(n))
    quick_sort(L)
    eq(L, list(range(n)), what="list after")
    L = list(range(n, 0, -1))
    quick_sort(L)
    eq(L, list(range(1, n + 1)), what="list after")


def test_quick_sort_many_duplicates():
    L = [i % 3 for i in range(5000)]
    quick_sort(L)
    eq(L, sorted([i % 3 for i in range(5000)]), what="list after")


def test_bonus_kth_smallest():
    rnd = random.Random(12)
    for _ in range(30):
        L = [rnd.randint(0, 30) for _ in range(rnd.randint(1, 30))]
        k = rnd.randint(0, len(L) - 1)
        eq(kth_smallest(list(L), k), sorted(L)[k])
def test_bonus_kth_smallest_does_not_sort_everything():
    import random as _r
    n = 6000
    values = list(range(n))
    _r.Random(1).shuffle(values)
    L, c = counted(values)
    eq(kth_smallest(L, n // 2), n // 2)
    fits(c.n, 12 * n, "comparisons (sorting everything would need about 20 n)")

'''

HINTS = [
    r'''
    Three zones plus an unexplored one. Keep three indices i <= j <= k:
    L[0..i-1] < pivot, L[i..j-1] == pivot, L[j..k-1] not yet inspected,
    L[k..end] > pivot. Start with i = j = 0 and k = len(L).
    ''',
    r'''
    While j < k look at L[j]:
      • < pivot : swap L[i] and L[j], then i and j both move right.
      • > pivot : k moves left FIRST, then swap L[j] and L[k]. Do NOT move j: the
                  cell that arrived has not been inspected yet.
      • == pivot: only j moves right.
    At the end return (i, j).
    quick_sort: pick the pivot value, partition, recurse on [lo, i[ and [j, hi[.
    You need a helper with lo and hi (partition works on a range): write
    _partition_range(L, lo, hi, pivot_value) and have partition call it.
    ''',
    r'''
    def _partition_range(L, lo, hi, pivot_value):
        i = lo
        j = lo
        k = hi
        while j < k:
            if L[j] < pivot_value:
                swap(L, i, j)
                i = i + 1
                j = j + 1
            elif L[j] > pivot_value:
                k = k - 1
                swap(L, j, k)
            else:
                j = j + 1
        return (i, j)

    def _quick(L, lo, hi):
        if hi - lo <= 1:
            return
        pivot_value = L[(lo + hi) // 2]
        (i, j) = _partition_range(L, lo, hi, pivot_value)
        _quick(L, lo, i)
        _quick(L, j, hi)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • INVARIANT with several zones: you can state exactly what each region of the list
    contains at every moment. The loop shrinks the "unknown" zone until it is empty.
  • IN-PLACE divide and conquer: the combine step disappears because partition
    already put every element on the correct side. Memory O(1) (plus recursion).
  • Three-way partition handles DUPLICATES elegantly: all the equal elements are
    in their final place after one pass.

TRICKS TO KEEP
  • When you swap with the right end (k), the element that arrives in L[j] is
    unknown: don't advance j. This single detail is the classic bug.
  • The pivot choice matters: the middle element makes sorted and reversed input
    fine; but an adversary can always build a bad input (O(n²)). Random pivots
    make bad cases extremely unlikely.

COMPLEXITY
  • partition: O(n) one pass. quick_sort: O(n log n) on average, O(n²) worst case.
  • quickselect (bonus): O(n) on average — cheaper than sorting!
'''

TEACHER = dict(
    source="classic Dutch flag; Info-sup sort questions",
    level=6, minutes=25,
    trains="multi-zone invariants, three-way partition, quicksort, quickselect",
    notes=r'''
Hardest chapter 6 exercise before the midpoint. Recursion depth with middle pivot stays small on sorted input (n=400 tested).
''',
)
