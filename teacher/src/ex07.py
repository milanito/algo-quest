ID = 7
SLUG = "reverse"
TITLE = "The mirror shelf"
CHAPTER = 1

STORY = r'''
A cheeky ghost put the whole shelf in mirror order: the first book is last,
the last is first. Ada: "We have no room for a second shelf. Fix it right where
it stands."
'''

MISSION = r'''
Write   reverse(L)   which reverses the list L IN PLACE (returns nothing).
No other list may be created: no append, no pop, no copy.
Use your `swap` from exercise 06 (already imported below).

For this to be the "mirror" of the exam: the element at position k must end at
position len(L) - 1 - k.
'''

EXAMPLES = r'''
>>> L = [1, 2, 3, 4, 5]
>>> reverse(L)
>>> L
[5, 4, 3, 2, 1]
>>> L = [1, 2, 3, 4]
>>> reverse(L)
>>> L
[4, 3, 2, 1]
'''

LINK = r'''
Built directly on exercise 06: swap does the exchange, reverse decides WHICH
pairs to exchange. The exam called this function "mystère" and asked for the
in-place version (Info-sup 2018).
'''

TEAM = r'''
Take 7 cards on the table (then 8). Reverse them by swapping two cards at a
time. How many swaps are necessary? What happens to the middle card when there
are 7? Is there a risk to "undo" your own work if you go too far? Decide where
to STOP before coding.
'''

SOLO = r'''
BONUS  is_palindrome(L): True if L reads the same forwards and backwards
([1, 2, 3, 2, 1] is a palindrome). Do it WITHOUT reversing anything: compare
the two ends and move towards the middle.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your `swap` from exercise 06
swap = previous(6, "swap")


def reverse(L):
    """Reverse L in place. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_palindrome(L):
    """BONUS: True if L reads the same in both directions."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

swap = previous(6, "swap")


def reverse(L):
    for i in range(len(L) // 2):
        swap(L, i, len(L) - 1 - i)


def is_palindrome(L):
    i = 0
    j = len(L) - 1
    while i < j and L[i] == L[j]:
        i = i + 1
        j = j - 1
    return i >= j
'''

TESTS = r'''
reverse = fn(EX, "reverse")
is_palindrome = fn(EX, "is_palindrome")


def test_odd_length():
    L = [1, 2, 3, 4, 5]
    is_none(reverse(L))
    eq(L, [5, 4, 3, 2, 1], what="list after")


def test_even_length():
    L = [1, 2, 3, 4]
    reverse(L)
    eq(L, [4, 3, 2, 1], what="list after")


def test_tiny_lists():
    L = []
    reverse(L)
    eq(L, [], what="list after")
    L = [7]
    reverse(L)
    eq(L, [7], what="list after")
    L = [1, 2]
    reverse(L)
    eq(L, [2, 1], what="list after")


def test_reversing_twice_gives_the_original():
    L = [4, 8, 15, 16, 23, 42]
    reverse(L)
    reverse(L)
    eq(L, [4, 8, 15, 16, 23, 42], what="list after")


def test_strings():
    L = ["a", "b", "c"]
    reverse(L)
    eq(L, ["c", "b", "a"], what="list after")


def test_really_in_place_no_other_list():
    L = Spy(list(range(1000)))
    reverse(L)
    eq(L.plain(), list(range(999, -1, -1)), what="list after")
    check(L.appends == 0 and L.pops == 0, "reverse must not use append/pop: the list is modified in place")
    fits(L.writes, 1000 + 2, "writes into the list (each element should move once)")


def test_bonus_palindromes():
    eq(is_palindrome([1, 2, 3, 2, 1]), True)
    eq(is_palindrome([1, 2, 2, 1]), True)
    eq(is_palindrome([1, 2, 3]), False)
    eq(is_palindrome([1, 2, 3, 1]), False)
    eq(is_palindrome([1, 2, 5, 2, 3, 1]), False)
    eq(is_palindrome([]), True)
    eq(is_palindrome([5]), True)


def test_bonus_palindrome_stops_early_and_keeps_list():
    L = Spy([1, 2] + [0] * 3000 + [3, 4])
    eq(is_palindrome(L), False)
    fits(L.reads, 6, "list elements read")
    check(L.writes == 0, "is_palindrome must not modify the list")
def test_no_other_list_is_created():
    check(not creates_list(EX, "reverse"),
          "reverse must work IN PLACE: no [] / append / new list is allowed inside it")

'''

HINTS = [
    r'''
    Think of two fingers: one at the beginning, one at the end. Swap what they
    point at, then move them one step towards each other.
    ''',
    r'''
    You only need to go through the FIRST HALF of the positions: for each i in the
    first half, its partner is at position  len(L) - 1 - i.
    How many iterations for 5 elements? for 4 elements? (Hint: integer division //)
    ''',
    r'''
    def reverse(L):
        for i in range(len(L) // 2):
            swap(L, i, len(L) - 1 - i)

    If you go through ALL positions instead of half, you swap every pair twice and
    the list returns to its original order!
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The TWO-ENDS pattern (two indices moving towards each other). It will come
    back for palindromes, partitioning in quicksort, and searching sorted data.
  • Symmetry: element i pairs with element n - 1 - i.
  • Reusing a tool (swap) instead of rewriting the 3 lines. If reverse breaks,
    you know whether the bug is in swap or in the loop.

TRICKS TO KEEP
  • Stop at the middle: len(L) // 2 swaps. For odd lengths, the middle element
    stays where it is: it is its own partner.
  • "In place" => the cost in extra memory is O(1): just a couple of variables.

COMPLEXITY
  • n / 2 swaps, i.e. about 3n/2 element copies. Memory: constant.
  • (The version with a new list costs n copies but also n memory.)
'''

TEACHER = dict(
    source="exam 2018-06 ex3 `mystère` (reverse in place) — also Info-sup 2018 TD",
    level=3, minutes=12,
    trains="two-ends loop, in place, reuse swap",
    notes=r'''
Common bug: looping over the whole list (undoes the work). The tests catch it.
''',
)
