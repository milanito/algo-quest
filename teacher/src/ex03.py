ID = 3
SLUG = "positions"
TITLE = "Where exactly?"
CHAPTER = 1

STORY = r'''
"Yes, we have book 42!" Ada says proudly. The visitor frowns: "Great, but WHERE?"
Time to return an address, not just a yes. Shelf slots are numbered from 0.
'''

MISSION = r'''
Write two functions on a list L (never modified):

  first_index(x, L)   position of the FIRST occurrence of x, or -1 if x is absent.
  last_index(x, L)    position of the LAST occurrence of x, or -1 if x is absent.
                      It must walk the list from the END and stop as soon as it
                      finds x (the tests spy on your reads).

(Also asked by the exam: always think about what -1 means: "nothing found".)
'''

EXAMPLES = r'''
>>> first_index(7, [3, 7, 1, 7])
1
>>> last_index(7, [3, 7, 1, 7])
3
>>> first_index(9, [3, 7, 1, 7])
-1
>>> last_index(9, [])
-1
'''

LINK = r'''
Exercise 02 said "yes or no". Exercise 03 says "where". Look: is_present(x, L)
is simply   first_index(x, L) != -1.   The same loop, a richer answer.
The same "first position where something happens" idea comes back in binary search (ex 20).
'''

TEAM = r'''
last_index could be written by running first_index on a reversed copy of the
list. Why is that a bad idea? (Think: memory, and cost when x sits at the end.)
Find the better idea together BEFORE coding.
'''

SOLO = r'''
BONUS  all_indexes(x, L): a NEW list with every position where x occurs,
in increasing order ([] if x is absent).
'''

ALLOW = []

STARTER = r'''
def first_index(x, L):
    """Position of the first x in L, or -1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def last_index(x, L):
    """Position of the last x in L, or -1. Walk from the end, stop early."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def all_indexes(x, L):
    """BONUS: new list of every position where x occurs."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def first_index(x, L):
    i = 0
    while i < len(L) and L[i] != x:
        i = i + 1
    if i < len(L):
        return i
    return -1


def last_index(x, L):
    i = len(L) - 1
    while i >= 0 and L[i] != x:
        i = i - 1
    return i


def all_indexes(x, L):
    result = []
    for i in range(len(L)):
        if L[i] == x:
            result.append(i)
    return result
'''

TESTS = r'''
first_index = fn(EX, "first_index")
last_index = fn(EX, "last_index")
all_indexes = fn(EX, "all_indexes")


def test_first_index_basic():
    eq(first_index(7, [3, 7, 1, 7]), 1)
    eq(first_index(3, [3, 7, 1, 7]), 0)
    eq(first_index(1, [3, 7, 1]), 2)


def test_first_index_absent_or_empty():
    eq(first_index(9, [3, 7, 1, 7]), -1)
    eq(first_index(9, []), -1)


def test_last_index_basic():
    eq(last_index(7, [3, 7, 1, 7]), 3)
    eq(last_index(3, [3, 7, 1, 7]), 0)
    eq(last_index(1, [3, 7, 1]), 2)


def test_last_index_absent_or_empty():
    eq(last_index(9, [3, 7, 1, 7]), -1)
    eq(last_index(9, []), -1)


def test_when_x_is_alone_both_agree():
    eq(first_index(5, [5]), 0)
    eq(last_index(5, [5]), 0)


def test_first_index_stops_early():
    L = Spy([0, 0, 42] + [0] * 5000)
    eq(first_index(42, L), 2)
    fits(L.reads, 5, "list elements read", "Stop as soon as you have the answer: do not go on reading the rest of the list.")


def test_last_index_walks_from_the_end():
    L = Spy([0] * 5000 + [42, 0, 0])
    eq(last_index(42, L), 5000)
    fits(L.reads, 8, "list elements read", "Stop as soon as you have the answer: do not go on reading the rest of the list.")


def test_the_list_is_not_modified():
    L = [4, 5, 4]
    before = list(L)
    first_index(4, L)
    last_index(4, L)
    unchanged(before, L)


def test_bonus_all_indexes():
    eq(all_indexes(7, [3, 7, 1, 7]), [1, 3])
    eq(all_indexes(9, [3, 7]), [])
    eq(all_indexes(2, [2, 2, 2]), [0, 1, 2])
'''

HINTS = [
    r'''
    first_index is almost your is_present from exercise 02. The only difference
    is what you return at the end: the index where you stopped, or -1.
    ''',
    r'''
    For last_index, start the index at the END (len(L) - 1) and go DOWN:
        i = len(L) - 1
        while i >= 0 and L[i] != x:
            i = i - 1
    When the loop ends, either i found x, or i went below 0.
    Bonus: notice that "i went below 0" already equals -1!
    ''',
    r'''
    def first_index(x, L):
        i = 0
        while i < len(L) and L[i] != x:
            i = i + 1
        if i < len(L):
            return i
        return -1

    def last_index(x, L):
        i = len(L) - 1
        while i >= 0 and L[i] != x:
            i = i - 1
        return i        # -1 automatically when not found
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Returning a POSITION with a sentinel value (-1 = "not found").
  • Walking a list backwards: start at len(L) - 1, stop at >= 0.
  • The same early-exit while-loop as exercise 02, specialised.

TRICKS TO KEEP
  • Where the loop stops IS the answer. If the loop ended "naturally" (index out
    of range) the element was absent — and for the backward loop that leaves
    i == -1, which is exactly the "not found" value. Elegant, but only if you
    noticed it. Check your own code for the same kind of shortcut.
  • Never build a reversed copy just to search backwards: O(n) memory and O(n)
    time for nothing. Walk with an index.

COMPLEXITY
  • first_index: best 1, worst n. last_index: best 1, worst n.
  • all_indexes cannot stop early: always n.

NEXT: instead of searching a known value, find the biggest and smallest ones.
'''

TEACHER = dict(
    source="exam 2017/2020 `test(x, L)` (search from the end); TD1 1.1",
    level=2, minutes=10,
    trains="sentinel -1, backward loop, early exit",
    notes=r'''
The exam function `test(x,L)` scans from the end and returns i >= 0. This exercise is its generalisation.
''',
)
