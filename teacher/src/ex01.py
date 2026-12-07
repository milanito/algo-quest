ID = 1
SLUG = "count"
TITLE = "How many copies?"
CHAPTER = 1

STORY = r'''
Ada points at a messy shelf. "The reading club wants every copy of book number
42. How many do we own? Count them — but don't move a single book."
'''

MISSION = r'''
Write   count(x, L)   which returns how many times the value x appears in the
list L. The list L must NOT be modified.

(In the course's pseudo-code language, lists start at 1; in Python they start
at 0. The first element is L[0], the last one is L[len(L) - 1].)
'''

EXAMPLES = r'''
>>> count(7, [3, 7, 1, 7, 7])
3
>>> count(5, [3, 7, 1])
0
>>> count(5, [])
0
>>> count("a", ["a", "b", "a"])
2
'''

LINK = r'''
First real brick of the chain: `count` will be reused in the very next exercise,
then again much later (binary search, sorted lists...). Write it cleanly.
'''

TEAM = r'''
Before coding: each of you proposes ONE tricky input for count (a list where a
naive code would fail). Write them down — your Skeptic checks them at the end.
Hint for the discussion: what about an empty list? all elements equal?
'''

SOLO = r'''
BONUS  count_between(lo, hi, L): how many elements e satisfy lo <= e <= hi ?
Same loop, just a different condition.
'''

ALLOW = []

STARTER = r'''
def count(x, L):
    """Return the number of occurrences of x in L (L is not modified)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_between(lo, hi, L):
    """BONUS: number of elements e of L with lo <= e <= hi."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def count(x, L):
    cpt = 0
    for i in range(len(L)):
        if L[i] == x:
            cpt = cpt + 1
    return cpt


def count_between(lo, hi, L):
    cpt = 0
    for i in range(len(L)):
        if L[i] >= lo and L[i] <= hi:
            cpt = cpt + 1
    return cpt
'''

TESTS = r'''
count = fn(EX, "count")
count_between = fn(EX, "count_between")


def test_several_occurrences():
    eq(count(7, [3, 7, 1, 7, 7]), 3)


def test_absent_value():
    eq(count(5, [3, 7, 1]), 0)


def test_empty_list():
    eq(count(5, []), 0)


def test_all_equal():
    eq(count(4, [4, 4, 4, 4]), 4)


def test_strings():
    eq(count("a", ["a", "b", "a"]), 2)


def test_first_and_last_elements_are_seen():
    eq(count(1, [1, 2, 3]), 1)
    eq(count(3, [1, 2, 3]), 1)


def test_list_is_not_modified():
    L = [5, 1, 5, 2]
    before = list(L)
    count(5, L)
    unchanged(before, L)


def test_big_list():
    L = [i % 10 for i in range(5000)]
    eq(count(3, L), 500)


def test_bonus_count_between():
    eq(count_between(3, 5, [1, 3, 4, 5, 6, 3]), 4)
    eq(count_between(10, 20, []), 0)
    eq(count_between(0, 0, [0, 1, 0]), 2)
'''

HINTS = [
    r'''
    You need a variable that remembers "how many so far" — an ACCUMULATOR.
    Start it at 0, look at every element once, and update it when the element
    is the one you are looking for. At the end, return it.
    ''',
    r'''
    Skeleton:
        cpt = 0
        for i in range(len(L)):
            if L[i] == x:
                ...
        return cpt
    Remember: indexes go from 0 to len(L) - 1, which is exactly what
    range(len(L)) gives you.
    ''',
    r'''
    def count(x, L):
        cpt = 0
        for i in range(len(L)):
            if L[i] == x:
                cpt = cpt + 1
        return cpt
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The ACCUMULATOR pattern: init before the loop, update inside, return after.
  • Translating "algo" pseudo-code (index from 1) into Python (index from 0).
    TD1 exercise 1.1 was exactly this function.

TRICKS TO KEEP
  • Always test the empty list first. Many bugs hide there (init the accumulator
    BEFORE the loop, not inside it!).
  • range(len(L)) visits every valid index and nothing else: no off-by-one.

COMPLEXITY
  • count always reads all n elements: it cannot stop earlier, because the last
    element might be one more copy. Cost: n comparisons, always.
    Keep this in mind for exercise 02, where we only need "is it there?".
'''

TEACHER = dict(
    source="TD1 1.1 (count); exams: count-style loops everywhere",
    level=1, minutes=8,
    trains="accumulator, 0-based indexes, empty list",
    notes=r'''
Check they init cpt outside the loop. The TEAM TALK (propose a tricky input) installs the habit
of thinking about edge cases before coding: reuse it all along.
''',
)
