ID = 22
SLUG = "merge_sort"
TITLE = "Divide and conquer"
CHAPTER = 6

STORY = r'''
A mountain of 100 000 unsorted books. Ada has an idea: "Split the pile in two,
let two apprentices sort each half — and when they are done, zip the two sorted
halves with the merge you built. The apprentices use the same trick."
'''

MISSION = r'''
Write, using your merge from exercise 21:

  extract(L, start, end)   a NEW list with the elements L[start], ..., L[end - 1]
                           (no slicing allowed! start <= end <= len(L)).
  merge_sort(L)            a NEW sorted list. Recursive: if L has 0 or 1 element it
                           is already sorted; otherwise cut it in two halves, sort
                           each half RECURSIVELY and merge. L is not modified.
                           It must handle 50 000 elements in a few seconds.
'''

EXAMPLES = r'''
>>> extract([10, 20, 30, 40, 50], 1, 4)
[20, 30, 40]
>>> merge_sort([5, 2, 9, 1, 5, 6])
[1, 2, 5, 5, 6, 9]
>>> merge_sort([])
[]
'''

LINK = r'''
merge (ex 21) is the engine, insertion/selection (ex 18, 19) are the slow rivals.
The tests compare the number of comparisons: you will SEE n log n beat n².
'''

TEAM = r'''
Draw the tree of calls for a list of 8 elements: how many levels? How many
elements are merged on each level? From this, derive the total cost without
writing any code. Then compare with the n²/2 of the previous chapter for n = 1000.
'''

SOLO = r'''
BONUS  count_inversions(L): the number of pairs (i, j) with i < j and L[i] > L[j],
in O(n log n), by counting during the merge: when an element of the RIGHT half is
taken before remaining elements of the left half, each remaining left element forms
an inversion with it. Return a number only (L unchanged).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your merge from exercise 21
merge = previous(21, "merge")


def extract(L, start, end):
    """New list [L[start], ..., L[end - 1]]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def merge_sort(L):
    """New sorted list, using recursion and merge."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_inversions(L):
    """BONUS: number of pairs i < j with L[i] > L[j], in O(n log n)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

merge = previous(21, "merge")


def extract(L, start, end):
    result = []
    for i in range(start, end):
        result.append(L[i])
    return result


def merge_sort(L):
    if len(L) <= 1:
        return extract(L, 0, len(L))
    mid = len(L) // 2
    left = merge_sort(extract(L, 0, mid))
    right = merge_sort(extract(L, mid, len(L)))
    return merge(left, right)


def _sort_count(L):
    if len(L) <= 1:
        return (extract(L, 0, len(L)), 0)
    mid = len(L) // 2
    (left, cl) = _sort_count(extract(L, 0, mid))
    (right, cr) = _sort_count(extract(L, mid, len(L)))
    result = []
    i = 0
    j = 0
    inv = cl + cr
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1
            inv = inv + len(left) - i
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1
    return (result, inv)


def count_inversions(L):
    (_, inv) = _sort_count(L)
    return inv
'''

TESTS = r'''
import random

extract = fn(EX, "extract")
merge_sort = fn(EX, "merge_sort")
count_inversions = fn(EX, "count_inversions")


def test_extract():
    eq(extract([10, 20, 30, 40, 50], 1, 4), [20, 30, 40])
    eq(extract([10, 20], 0, 2), [10, 20])
    eq(extract([10, 20], 1, 1), [])
    eq(extract([], 0, 0), [])


def test_extract_gives_a_new_list():
    L = [1, 2, 3]
    R = extract(L, 0, 3)
    R[0] = 99
    eq(L, [1, 2, 3], "extract must build a NEW list")


@pytest.mark.parametrize("L", [
    [], [1], [2, 1], [5, 2, 9, 1, 5, 6], [3, 3, 3], [4, 3, 2, 1], [1, 2, 3, 4, 5], [9, 1, 8, 2, 7, 3],
])
def test_merge_sort_small(L):
    original = list(L)
    eq(merge_sort(L), sorted(original))
    unchanged(original, L)


def test_merge_sort_random():
    rnd = random.Random(22)
    for _ in range(40):
        L = [rnd.randint(-50, 50) for _ in range(rnd.randint(0, 60))]
        eq(merge_sort(list(L)), sorted(L))


def test_n_log_n_comparisons():
    rnd = random.Random(5)
    n = 4096
    values = list(range(n))
    rnd.shuffle(values)
    L, c = counted(values)
    R = merge_sort(L)
    eq(plain(R), list(range(n)))
    fits(c.n, n * 13, "comparisons for n = %d (the limit is 13 n; merge sort needs about n log2 n = 12 n)" % n)


def test_big_input():
    rnd = random.Random(8)
    L = [rnd.randint(0, 10 ** 6) for _ in range(50000)]
    eq(merge_sort(L), sorted(L))


def test_bonus_count_inversions():
    eq(count_inversions([1, 2, 3]), 0)
    eq(count_inversions([3, 2, 1]), 3)
    eq(count_inversions([2, 4, 1, 3]), 3)
    eq(count_inversions([]), 0)
    rnd = random.Random(2)
    L = [rnd.randint(0, 20) for _ in range(40)]
    brute = sum(1 for i in range(40) for j in range(i + 1, 40) if L[i] > L[j])
    eq(count_inversions(list(L)), brute)
    big = list(range(20000, 0, -1))
    eq(count_inversions(big), 20000 * 19999 // 2)
def test_merge_sort_returns_a_new_list_even_for_tiny_lists():
    for L in ([], [5]):
        R = merge_sort(L)
        check(R is not L, "merge_sort must return a NEW list, even when L has 0 or 1 element")

'''

HINTS = [
    r'''
    extract: a loop over range(start, end) that appends L[i] to a new list.
    merge_sort: the base case is a list of 0 or 1 element (nothing to sort).
    ''',
    r'''
    The recursive case: mid = len(L) // 2. Make the left half
    extract(L, 0, mid) and the right half extract(L, mid, len(L)). Sort each one
    with merge_sort (yes, the function calls ITSELF) and return merge(left, right).
    Trust the recursion: assume merge_sort works on shorter lists.
    ''',
    r'''
    def extract(L, start, end):
        result = []
        for i in range(start, end):
            result.append(L[i])
        return result

    def merge_sort(L):
        if len(L) <= 1:
            return extract(L, 0, len(L))
        mid = len(L) // 2
        left = merge_sort(extract(L, 0, mid))
        right = merge_sort(extract(L, mid, len(L)))
        return merge(left, right)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • DIVIDE AND CONQUER: split, solve smaller copies of the SAME problem, combine.
    The base case stops the recursion; the combine step (merge) does the work.
  • Recursion on lists WITHOUT slicing: you built extract yourself, so you know
    that "taking half a list" has a cost (O(n)) and is not free.
  • Seeing n log n: the call tree has about log2 n levels and each level merges n
    elements in total.

TRICKS TO KEEP
  • Write recursion in three questions: what is the smallest case? How do I reduce
    to smaller cases? How do I combine the answers?
  • Merge sort is stable and has the same cost on all inputs. Its price is O(n)
    extra memory (insertion and selection sorts need none).

COMPLEXITY
  • O(n log n) time (best, average and worst), O(n) extra memory, recursion depth log2 n.
'''

TEACHER = dict(
    source="classic; Info-sup sorting exercises (merge / mergesort)",
    level=5, minutes=20,
    trains="divide and conquer, recursion, cost analysis from a call tree",
    notes=r'''
Recursion depth is only log n, so no recursion-limit problem even at 50000 elements.
''',
)
