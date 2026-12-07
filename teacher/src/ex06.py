ID = 6
SLUG = "swap"
TITLE = "Swap and replace"
CHAPTER = 1

STORY = r'''
The storm didn't only mix up the order: two shelves got mixed, and one title was
misprinted on every copy. For the first time you will not just LOOK at the shelf,
you will change it — with your own hands (in the same shelf, no photocopy!).
'''

MISSION = r'''
Two functions that work IN PLACE: they modify the list they receive and return
NOTHING (just like Python's own  list.sort()  does).

  swap(L, i, j)             exchange the elements at positions i and j.
  replace_all(L, x, y)      every element equal to x becomes y.

Hint of vocabulary: "in place" means you must not create a new list. If your
function ends with   return something   it is probably not in place.
'''

EXAMPLES = r'''
>>> L = [10, 20, 30, 40]
>>> swap(L, 0, 3)
>>> L
[40, 20, 30, 10]

>>> L = [5, 1, 5, 2, 5]
>>> replace_all(L, 5, 0)
>>> L
[0, 1, 0, 2, 0]
'''

LINK = r'''
`swap` is the most important tool of the next 20 exercises: reverse (07),
insertion sort (18), selection sort (19), partition (23)...
Write it once, write it well. (Remember the temp-variable trick: you cannot
overwrite L[i] before you saved it!)
'''

TEAM = r'''
Use two glasses: one with water, one with juice. How do you swap their contents
using only ONE extra empty glass? Now do the same with two list cells.
Write the steps on paper (3 lines), THEN code.
'''

SOLO = r'''
BONUS  rotate_left(L): in place, the first element goes to the end and all the
others move one step to the left. [1, 2, 3, 4] becomes [2, 3, 4, 1].
[] stays [] (nothing to do, no error).
(You'll need this shifting idea for sorted lists soon.)
'''

ALLOW = []

STARTER = r'''
def swap(L, i, j):
    """Exchange L[i] and L[j], in place. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def replace_all(L, x, y):
    """Every x in L becomes y, in place. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def rotate_left(L):
    """BONUS: in place, first element goes to the end. Returns nothing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def swap(L, i, j):
    tmp = L[i]
    L[i] = L[j]
    L[j] = tmp


def replace_all(L, x, y):
    for i in range(len(L)):
        if L[i] == x:
            L[i] = y


def rotate_left(L):
    if len(L) > 1:
        first = L[0]
        for i in range(len(L) - 1):
            L[i] = L[i + 1]
        L[len(L) - 1] = first
'''

TESTS = r'''
swap = fn(EX, "swap")
replace_all = fn(EX, "replace_all")
rotate_left = fn(EX, "rotate_left")


def test_swap_two_positions():
    L = [10, 20, 30, 40]
    is_none(swap(L, 0, 3))
    eq(L, [40, 20, 30, 10], what="list after")


def test_swap_neighbours_and_middle():
    L = [1, 2, 3, 4, 5]
    swap(L, 1, 2)
    eq(L, [1, 3, 2, 4, 5], what="list after")


def test_swap_same_position_changes_nothing():
    L = [1, 2, 3]
    swap(L, 1, 1)
    eq(L, [1, 2, 3], what="list after")


def test_swap_works_with_any_values():
    L = ["a", "b", "c"]
    swap(L, 0, 2)
    eq(L, ["c", "b", "a"], what="list after")


def test_replace_all_occurrences():
    L = [5, 1, 5, 2, 5]
    is_none(replace_all(L, 5, 0))
    eq(L, [0, 1, 0, 2, 0], what="list after")


def test_replace_absent_value_changes_nothing():
    L = [1, 2, 3]
    replace_all(L, 9, 0)
    eq(L, [1, 2, 3], what="list after")


def test_replace_in_empty_list():
    L = []
    replace_all(L, 1, 2)
    eq(L, [], what="list after")


def test_replace_first_and_last():
    L = [7, 1, 7]
    replace_all(L, 7, 8)
    eq(L, [8, 1, 8], what="list after")


def test_replace_x_by_x():
    L = [1, 1, 2]
    replace_all(L, 1, 1)
    eq(L, [1, 1, 2], what="list after")


def test_replace_does_not_create_lists():
    L = Spy([1, 2, 1, 2])
    replace_all(L, 1, 9)
    eq(L.plain(), [9, 2, 9, 2], what="list after")
    check(L.appends == 0 and L.pops == 0, "replace_all must modify the list in place: no append / pop needed")


def test_bonus_rotate_left():
    L = [1, 2, 3, 4]
    is_none(rotate_left(L))
    eq(L, [2, 3, 4, 1], what="list after")
    L = [9]
    rotate_left(L)
    eq(L, [9], what="list after")
    L = []
    rotate_left(L)
    eq(L, [], what="list after")
def test_bonus_rotate_two_elements():
    L = [1, 2]
    rotate_left(L)
    eq(L, [2, 1], what="list after")

'''

HINTS = [
    r'''
    swap: you cannot write L[i] = L[j] straight away, you would lose the old
    L[i]. Park it in a temporary variable first.
    ''',
    r'''
    Three lines:
        tmp = L[i]
        L[i] = L[j]
        L[j] = ...      # what goes here?
    For replace_all: walk through ALL the positions with a for loop and, when
    L[i] == x, assign L[i] = y. No return statement!
    ''',
    r'''
    def swap(L, i, j):
        tmp = L[i]
        L[i] = L[j]
        L[j] = tmp

    def replace_all(L, x, y):
        for i in range(len(L)):
            if L[i] == x:
                L[i] = y

    rotate_left: save L[0], shift every element one step left in a loop
    (L[i] = L[i + 1]), then put the saved value in the last cell.
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • IN PLACE functions: they change the list you gave them and return None.
    Lists are shared, not copied: the caller sees your changes. (An exam wording
    to remember: "the list given as a parameter is modified, no other list may be
    created" — Info-sup 2016.)
  • The TEMPORARY VARIABLE trick to exchange two values.
  • Looping over POSITIONS (not values): to assign, you need L[i] on the left of =.
    `for e in L: e = y` would change nothing.

TRICKS TO KEEP
  • Python also allows  L[i], L[j] = L[j], L[i]  . Elegant, but it hides the
    temporary variable. Understand the 3-line version first: the exams' pseudo-code
    and the C language need it.
  • If a test says "your function returned [...]" for an in-place exercise, you
    probably wrote  return L  : remove it.

COMPLEXITY
  • swap: 3 assignments, independent of the list size. replace_all: n. rotate_left: n.

NEXT: reverse a whole shelf, with nothing but swaps.
'''

TEACHER = dict(
    source="exam 2016 `change` (in place replace), 2018-06 `mystère` (in place); swap = TD tool",
    level=2, minutes=10,
    trains="in place, temp variable, aliasing of lists",
    notes=r'''
The None-return check teaches the Python convention (list.sort returns None). Students who `return L` get a clear message.
''',
)
