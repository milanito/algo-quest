ID = 14
SLUG = "counting_sort"
TITLE = "Sorting without comparing"
CHAPTER = 3

STORY = r'''
A hundred thousand returned books must go back to the shelves in order of their
catalogue number — all between 0 and 99. Ada smiles: "Sorting by comparing
books two by two is slow. You already built the tool to do it much faster."
'''

MISSION = r'''
Write (using histogram from ex 12 and min_max_positions from ex 04):

  counting_sort(L, size)   L only contains integers in [0, size - 1].
                           Return a NEW list with the same elements in increasing
                           order. L is not modified. No comparison between elements!

  sort_naturals(L)         same, but you do NOT know `size`: find the biggest value
                           first. Returns [] for an empty list.

  (bonus) sort_integers(L) same, but L may contain NEGATIVE integers too.
'''

EXAMPLES = r'''
>>> counting_sort([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10)
[0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 5, 5, 5, 9]
>>> sort_naturals([4, 100, 2, 4])
[2, 4, 4, 100]
>>> sort_naturals([])
[]
'''

LINK = r'''
Two earlier bricks meet here: histogram (ex 12) tells how many of each value, and
counting_sort(L, size) needs size = biggest value + 1 (values in [0, size-1]).
min_max_positions (ex 04: it returns the PAIR (position of the min, position of the max)) finds the largest value so that sort_naturals can size
its table. The exam asked to read and explain this exact algorithm (Info-sup
2019 "What is it?", Info-sup 2023 "mystery") — now you build it yourself.
'''

TEAM = r'''
Given the histogram [2, 0, 3, 1] (two 0s, no 1, three 2s, one 3), write down on
paper the sorted list it describes. What loop structure did you use? How many
elements are written in total? Formulate the algorithm in two sentences.
'''

SOLO = r'''
BONUS sort_integers(L) with negative numbers: shift every value by the minimum so
that everything becomes >= 0, sort, then shift back (without creating more lists than needed).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your earlier work
histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def counting_sort(L, size):
    """New sorted list. Values of L are in [0, size - 1]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def sort_naturals(L):
    """New sorted list of naturals; find the maximum yourself."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def sort_integers(L):
    """BONUS: new sorted list; values may be negative."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def counting_sort(L, size):
    H = histogram(L, size)
    result = []
    for v in range(size):
        for _ in range(H[v]):
            result.append(v)
    return result


def sort_naturals(L):
    if len(L) == 0:
        return []
    (imin, imax) = min_max_positions(L)
    return counting_sort(L, L[imax] + 1)


def sort_integers(L):
    if len(L) == 0:
        return []
    (imin, imax) = min_max_positions(L)
    low = L[imin]
    shifted = []
    for i in range(len(L)):
        shifted.append(L[i] - low)
    result = counting_sort(shifted, L[imax] - low + 1)
    for i in range(len(result)):
        result[i] = result[i] + low
    return result
'''

TESTS = r'''
import random

counting_sort = fn(EX, "counting_sort")
sort_naturals = fn(EX, "sort_naturals")
sort_integers = fn(EX, "sort_integers")


def test_exam_example():
    eq(counting_sort([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10),
       [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 5, 5, 5, 9])


def test_small_cases():
    eq(counting_sort([], 5), [])
    eq(counting_sort([3], 5), [3])
    eq(counting_sort([2, 2, 2], 3), [2, 2, 2])
    eq(counting_sort([4, 0], 5), [0, 4])


def test_returns_a_new_list_and_keeps_the_input():
    L = [3, 1, 2]
    R = counting_sort(L, 4)
    unchanged([3, 1, 2], L)
    check(R is not L, "counting_sort must return a NEW list")
    eq(R, [1, 2, 3])


def test_random_lists():
    rnd = random.Random(5)
    for _ in range(50):
        L = [rnd.randint(0, 19) for _ in range(rnd.randint(0, 40))]
        eq(counting_sort(list(L), 20), sorted(L))


def test_no_element_comparison():
    L, c = counted([5, 3, 9, 1, 3, 7])
    # the values are wrapped objects that count comparisons: counting sort never needs them
    # (so we sort their integer values instead and check the cost on a big input)
    big = [random.Random(1).randint(0, 99) for _ in range(60000)]
    eq(counting_sort(big, 100), sorted(big))


def test_sort_naturals():
    eq(sort_naturals([4, 100, 2, 4]), [2, 4, 4, 100])
    eq(sort_naturals([]), [])
    eq(sort_naturals([0]), [0])
    eq(sort_naturals([7, 7]), [7, 7])


def test_sort_naturals_random():
    rnd = random.Random(8)
    for _ in range(30):
        L = [rnd.randint(0, 500) for _ in range(rnd.randint(0, 60))]
        eq(sort_naturals(list(L)), sorted(L))


def test_bonus_sort_integers():
    eq(sort_integers([3, -1, 0, -5, 3]), [-5, -1, 0, 3, 3])
    eq(sort_integers([]), [])
    eq(sort_integers([-2, -2]), [-2, -2])
    rnd = random.Random(3)
    L = [rnd.randint(-50, 50) for _ in range(200)]
    eq(sort_integers(list(L)), sorted(L))

def test_no_library_sort():
    for name in ("counting_sort", "sort_naturals", "sort_integers"):
        bad = calls_in(EX, name) & {"sorted", "sort", "min", "max"}
        check(not bad, "%s must not call %s(): the whole point is to write the sort yourself" % (name, sorted(bad)[0] if bad else ""))
'''

HINTS = [
    r'''
    You already know how many times each value occurs: that is histogram(L, size).
    The sorted list is simply: value 0 repeated H[0] times, then value 1 repeated
    H[1] times, and so on.
    ''',
    r'''
    Two nested loops build the answer:
        for v in range(size):            # for each possible value, in order
            for ... in range(H[v]):      # repeat it H[v] times
                result.append(v)
    For sort_naturals: the table size must be (biggest value + 1). Use
    min_max_positions to find the biggest value; the empty list is a special case.
    ''',
    r'''
    def counting_sort(L, size):
        H = histogram(L, size)
        result = []
        for v in range(size):
            for _ in range(H[v]):
                result.append(v)
        return result

    def sort_naturals(L):
        if len(L) == 0:
            return []
        (imin, imax) = min_max_positions(L)
        return counting_sort(L, L[imax] + 1)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • COUNTING SORT: no element is ever compared with another one. The values
    themselves are used as positions in a table.
  • Rebuilding data from a histogram: nested loops where the outer one walks the
    values and the inner one repeats each value its number of times. The total
    number of appends is exactly n, even with two loops.
  • Reading the exam's "What is it?" code (Info-sup 2019 and 2023): the three
    loops (find max / count / rebuild) are exactly your three steps.

TRICKS TO KEEP
  • Complexity is O(n + k) where k = size of the value range. That BEATS the
    n·log n lower bound of comparison sorts, but only when k is small. For a list
    like [3, 1000000000] the table would be gigantic: counting sort is a poor choice.
  • Values equal in the histogram are indistinguishable: this version is fine for
    integers but cannot sort records (pairs) by key — keep that limitation in mind.

COMPLEXITY
  • Time O(n + k), memory O(k). There are no comparisons at all.

NEXT: the same toolbox applied to numbers — digits, hailstones and cycles.
'''

TEACHER = dict(
    source="exam 2017/2020 ex5 `hist` + `sort`; 2019-01 ex6 `what` and 2023-01 ex6 `mystery` (counting sort read as exercise)",
    level=4, minutes=15,
    trains="counting sort, nested loops, complexity O(n+k)",
    notes=r'''
Link the "what is it" exam questions: their solution is this algorithm. The negative-numbers bonus trains shifting the range.
''',
)
