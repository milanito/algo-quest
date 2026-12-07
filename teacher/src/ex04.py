ID = 4
SLUG = "min_max"
TITLE = "Oldest and newest"
CHAPTER = 1

STORY = r'''
Ada wants a plaque in the entrance hall: "Oldest book" and "Newest book". The
shelf holds publication years (a list of integers). You don't know the values in
advance — you have to FIND them, and report where they sit.
'''

MISSION = r'''
Write  min_max_positions(L)  which returns a pair (pos_min, pos_max):
the positions of the smallest value and of the biggest value of the list L.

  • When several elements share the minimum (or the maximum), return the
    position of the FIRST one.
  • If L is empty, raise an exception:   raise Exception("empty list")
  • L must not be modified. Go through the list only ONCE.
'''

EXAMPLES = r'''
>>> min_max_positions([1, 8, -2, 9, 12, -5, 0, 25, 12])
(5, 7)
>>> min_max_positions([8, 5, 8, 5, 8])
(1, 0)
>>> min_max_positions([4])
(0, 0)
>>> min_max_positions([])
Exception: empty list
'''

LINK = r'''
Exercises 01-03 looked for a KNOWN value. Here we look for an UNKNOWN one:
the best candidate so far is remembered (by its position!) and challenged by
every new element. You will call min_max_positions many times later:
hailstones (ex 16) and counting sort (ex 14); the same "remember the best candidate" idea returns in selection sort (ex 19).
'''

TEAM = r'''
Everyone: how do you find the tallest person in a classroom without measuring
everybody twice? Describe the procedure in 3 steps, then say what the "champion
so far" is at the very beginning (before looking at anybody).
'''

SOLO = r'''
BONUS  value_range(L): the difference (max - min) of the values of L, computed
with your min_max_positions. Raise the same exception for [].
'''

ALLOW = []

STARTER = r'''
def min_max_positions(L):
    """(position of the first minimum, position of the first maximum).
    Raise Exception("empty list") if L is empty."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def value_range(L):
    """BONUS: max(L) - min(L) using min_max_positions."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def min_max_positions(L):
    if len(L) == 0:
        raise Exception("empty list")
    imin = 0
    imax = 0
    for i in range(1, len(L)):
        if L[i] < L[imin]:
            imin = i
        if L[i] > L[imax]:
            imax = i
    return (imin, imax)


def value_range(L):
    (imin, imax) = min_max_positions(L)
    return L[imax] - L[imin]
'''

TESTS = r'''
min_max_positions = fn(EX, "min_max_positions")
value_range = fn(EX, "value_range")


def test_exam_example():
    eq(min_max_positions([1, 8, -2, 9, 12, -5, 0, 25, 12]), (5, 7))


def test_first_occurrence_wins_on_ties():
    eq(min_max_positions([8, 5, 8, 5, 8]), (1, 0))


def test_single_element():
    eq(min_max_positions([4]), (0, 0))


def test_all_equal():
    eq(min_max_positions([3, 3, 3]), (0, 0))


def test_sorted_and_reversed():
    eq(min_max_positions([1, 2, 3, 4]), (0, 3))
    eq(min_max_positions([4, 3, 2, 1]), (3, 0))


def test_negative_values():
    eq(min_max_positions([-3, -9, -1, -9]), (1, 2))


def test_empty_list_raises_exception():
    e = raises(min_max_positions, [])
    check(str(e) == "empty list", 'the message must be exactly "empty list", you wrote %r' % str(e))


def test_one_pass_only():
    L = Spy(list(range(1000)))
    min_max_positions(L)
    fits(L.reads, 4 * 1000 + 4, "list elements read")


def test_list_is_not_modified():
    L = [5, 1, 9, 1]
    before = list(L)
    min_max_positions(L)
    unchanged(before, L)


def test_bonus_value_range():
    eq(value_range([4, 10, 2]), 8)
    eq(value_range([7]), 0)
    raises(value_range, [])
def test_a_single_loop_over_the_list():
    check(loops_over(EX, "min_max_positions") == 1,
          "the statement asks for ONE pass: a single loop must find both the minimum and the maximum")

'''

HINTS = [
    r'''
    Don't remember the VALUE of the champion: remember its POSITION. You need
    one variable for the position of the minimum, another for the maximum.
    ''',
    r'''
    Initialise both champions with position 0 (the first element is the champion
    before anyone else shows up). Then challenge them with positions 1, 2, 3...
        if L[i] < L[imin]: ...
        if L[i] > L[imax]: ...
    Use STRICT comparisons (< and >) so that the FIRST one wins on ties.
    Don't forget the empty list: L[0] would crash there.
    ''',
    r'''
    def min_max_positions(L):
        if len(L) == 0:
            raise Exception("empty list")
        imin = 0
        imax = 0
        for i in range(1, len(L)):
            if L[i] < L[imin]:
                imin = i
            if L[i] > L[imax]:
                imax = i
        return (imin, imax)
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The CHAMPION pattern: keep the best so far, challenge it with every element.
  • Remember a POSITION rather than a value: from a position you can always get
    the value (L[i]), but not the other way round. Several later exercises need
    the position (Syracuse, matrices, counting sort).
  • Raising an exception for an invalid input (an empty list has no minimum).

TRICKS TO KEEP
  • Initialise the champion with the first ELEMENT, never with a magic value
    like 0 or 999999: values can be negative or huge.
  • Strict < / > => first occurrence wins; <= / >= => last occurrence wins.
    You choose the tie rule by choosing the operator.

COMPLEXITY
  • One pass: n-1 iterations, about 2(n-1) comparisons. (A neat trick compares
    elements by PAIRS first and needs only about 3n/2 comparisons. Curious? Try it!)
'''

TEACHER = dict(
    source="exam 2018 `posMiniMaxi` (positions of min and max, exception on empty)",
    level=2, minutes=10,
    trains="champion pattern, position vs value, exceptions",
    notes=r'''
Frequent error: initialising min with 0 or a large constant. The tie test catches '<=' variants.
''',
)
