ID = 5
SLUG = "is_sorted"
TITLE = "Is the shelf in order?"
CHAPTER = 1

STORY = r'''
Ada's old assistant left her this checking function before leaving. "It works",
she says, "but the library has 10 000 books and it takes forever. Can you do
better?" She hands you the old code:
'''

MISSION = r'''
Ada's old function (written in Python for you):

      def old_check(L):
          ok = True
          i = 0
          while i < len(L) - 1:
              if L[i] > L[i + 1]:
                  ok = False
              i = i + 1
          return ok

1) What does old_check do? (Discuss it with your team first!)
2) Write   is_sorted(L)   which returns True if the elements of L are in
   increasing order (equal neighbours are fine: [1, 5, 5, 12] is sorted),
   and False otherwise. It must be FASTER than old_check: stop reading as
   soon as the answer is known. L must not be modified.
'''

EXAMPLES = r'''
>>> is_sorted([1, 5, 5, 12, 25])
True
>>> is_sorted([4, 3, 2, 1])
False
>>> is_sorted([4])
True
>>> is_sorted([])
True
'''

LINK = r'''
Exercise 02 stopped as soon as it FOUND something. Here you stop as soon as you
find a COUNTER-EXAMPLE. Same idea, seen from the other side. Sorted lists are
the stars of Chapter 5, so is_sorted will be handy to check your own work.
'''

TEAM = r'''
Question to settle BEFORE coding: to prove that a list is NOT sorted, how many
adjacent pairs do you need to look at, at least? And to prove that it IS sorted?
Why does this asymmetry matter for the loop you write?
'''

SOLO = r'''
BONUS  is_strictly_sorted(L): True when each element is STRICTLY smaller than
the next (so [1, 5, 5] is not strictly sorted).
'''

ALLOW = []

STARTER = r'''
def is_sorted(L):
    """True if L is in increasing order (ties allowed). Stop early."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_strictly_sorted(L):
    """BONUS: True if each element is strictly smaller than the next one."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def is_sorted(L):
    i = 0
    while i < len(L) - 1 and L[i] <= L[i + 1]:
        i = i + 1
    return i >= len(L) - 1


def is_strictly_sorted(L):
    i = 0
    while i < len(L) - 1 and L[i] < L[i + 1]:
        i = i + 1
    return i >= len(L) - 1
'''

TESTS = r'''
is_sorted = fn(EX, "is_sorted")
is_strictly_sorted = fn(EX, "is_strictly_sorted")


def test_sorted_lists():
    eq(is_sorted([1, 5, 5, 12, 25]), True)
    eq(is_sorted([1, 2, 3]), True)


def test_unsorted_lists():
    eq(is_sorted([4, 3, 2, 1]), False)
    eq(is_sorted([1, 2, 4, 3]), False)
    eq(is_sorted([2, 1]), False)


def test_tiny_lists_are_sorted():
    eq(is_sorted([4]), True)
    eq(is_sorted([]), True)


def test_equal_elements_are_ok():
    eq(is_sorted([7, 7, 7, 7]), True)


def test_problem_at_the_very_end():
    eq(is_sorted([1, 2, 3, 4, 5, 6, 5]), False)


def test_negative_numbers():
    eq(is_sorted([-5, -3, -3, 0]), True)
    eq(is_sorted([0, -3]), False)


def test_stops_at_the_first_problem():
    L = Spy([1, 2, 3, 0] + list(range(5000)))
    eq(is_sorted(L), False)
    fits(L.reads, 10, "list elements read")


def test_whole_list_read_at_most_twice_when_sorted():
    L = Spy(list(range(4000)))
    eq(is_sorted(L), True)
    fits(L.reads, 2 * 4000 + 4, "list elements read")


def test_list_is_not_modified():
    L = [3, 1, 2]
    before = list(L)
    is_sorted(L)
    unchanged(before, L)


def test_bonus_strictly_sorted():
    eq(is_strictly_sorted([1, 2, 3]), True)
    eq(is_strictly_sorted([1, 5, 5]), False)
    eq(is_strictly_sorted([]), True)
    eq(is_strictly_sorted([9]), True)
def test_first_pair_is_checked():
    eq(is_strictly_sorted([1, 1, 2, 3]), False)
    eq(is_strictly_sorted([3, 3, 5]), False)
    eq(is_strictly_sorted([2, 1, 3]), False)
    eq(is_sorted([2, 1, 3]), False)
    eq(is_sorted([2, 1]), False)

'''

HINTS = [
    r'''
    A list is sorted when EVERY pair of neighbours (L[i], L[i+1]) is in order.
    So it is NOT sorted as soon as ONE pair is out of order — and then you can
    stop immediately.
    ''',
    r'''
    Walk with an index i from 0 and keep going WHILE the pair (L[i], L[i+1]) is
    in order. The last pair is (L[n-2], L[n-1]), so i must stay < len(L) - 1.
        i = 0
        while i < len(L) - 1 and L[i] <= L[i + 1]:
            i = i + 1
    How do you know, after the loop, whether you stopped because of a problem or
    because you reached the end?
    ''',
    r'''
    def is_sorted(L):
        i = 0
        while i < len(L) - 1 and L[i] <= L[i + 1]:
            i = i + 1
        return i >= len(L) - 1

    (If you stopped before the end, a pair was out of order. For [] and [x],
    len(L) - 1 is <= 0, the loop does not run, and the answer is True.)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Reading the code of someone else. old_check is correct but keeps looping
    after it has found a problem (it only sets ok = False). It always costs n-1
    iterations. This very function, and the optimisation, are exam classics
    (Info-sup 2016, 2018 and 2019: "What does this function do? ... write a more
    optimal Python version").
  • A loop that proves a UNIVERSAL statement ("for ALL pairs, ...") stops at the
    first counter-example. "There exists..." stops at the first example.

TRICKS TO KEEP
  • The number of pairs is n - 1, not n. The loop bound i < len(L) - 1 prevents
    reading L[n]. Say "pairs = n - 1" out loud when you write the loop.
  • Empty list and one-element list are sorted: the loop simply never runs.

COMPLEXITY
  • Best case 1 comparison (the first pair is wrong), worst case n-1 (the list is
    sorted: you must check everything, no shortcut for a positive answer).

NEXT: you have looked at lists. Time to MODIFY them in place.
'''

TEACHER = dict(
    source="exam 2016 ex3, 2018 ex3, 2019-06 ex3, TD1 3.3",
    level=2, minutes=10,
    trains="universal check, early exit, n-1 pairs",
    notes=r'''
Appears in 4 exams. Debrief the "what does old_check do" question (is_sorted but slow).
''',
)
