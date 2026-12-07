ID = 12
SLUG = "histogram"
TITLE = "Pigeonholes"
CHAPTER = 3

STORY = r'''
Welcome to the Counting Desk. Readers return books and each book carries a
shelf number between 0 and 9. Ada gives you ten empty boxes: "Don't search for
each number separately. Walk through the returned books ONCE and drop a token in
the right box."
'''

MISSION = r'''
Write three functions:

  new_list(n, val)       a NEW list of n elements, all equal to val
                         (n = 0 gives []). You will use it everywhere from now on.
  histogram(L, size)     L only contains integers between 0 and size - 1.
                         Return a list H of length `size` such that H[v] is the
                         number of times v appears in L.
                         You must read L ONLY ONCE (one loop over L, no second pass).
  (bonus) cumulative(H)  a new list C with C[i] = H[0] + H[1] + ... + H[i].
'''

EXAMPLES = r'''
>>> new_list(5, 42)
[42, 42, 42, 42, 42]
>>> new_list(0, 42)
[]
>>> histogram([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10)
[5, 3, 3, 1, 0, 3, 0, 0, 0, 1]
>>> histogram([1, 0, 1, 0, 1, 0, 1, 0, 1], 10)
[4, 5, 0, 0, 0, 0, 0, 0, 0, 0]
'''

LINK = r'''
Chapter 2 asked yes/no questions about patterns. Chapter 3 is about COUNTING with
a table: instead of calling count(v, L) once per value v (n reads each time!), you
read L once and update a table of counters. new_list will build your tables.
'''

TEAM = r'''
On the whiteboard, simulate histogram([2, 0, 2, 1, 2], 3) step by step: draw the
three boxes and update them one book at a time. Then answer: what is the
relationship between a value v and the position of its counter?
'''

SOLO = r'''
Check by hand: adding all the counters of H should always give len(L). Why? Write it as a comment.
BONUS cumulative(H): prefix sums, used by the advanced sorts (counting sort in
its stable form, radix sort).
'''

ALLOW = []

STARTER = r'''
def new_list(n, val):
    """A new list of n elements, all equal to val."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def histogram(L, size):
    """H[v] = number of occurrences of v in L (0 <= v < size). One pass over L."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def cumulative(H):
    """BONUS: new list C with C[i] = H[0] + ... + H[i]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def new_list(n, val):
    result = []
    for i in range(n):
        result.append(val)
    return result


def histogram(L, size):
    H = new_list(size, 0)
    for i in range(len(L)):
        H[L[i]] = H[L[i]] + 1
    return H


def cumulative(H):
    C = []
    total = 0
    for i in range(len(H)):
        total = total + H[i]
        C.append(total)
    return C
'''

TESTS = r'''
new_list = fn(EX, "new_list")
histogram = fn(EX, "histogram")
cumulative = fn(EX, "cumulative")


def test_new_list():
    eq(new_list(5, 42), [42, 42, 42, 42, 42])
    eq(new_list(0, 42), [])
    eq(new_list(1, "a"), ["a"])
    eq(new_list(3, 0), [0, 0, 0])


def test_each_call_gives_a_fresh_list():
    a = new_list(3, 0)
    b = new_list(3, 0)
    a[0] = 99
    eq(b, [0, 0, 0], "two calls must not share the same list")


def test_histogram_exam_examples():
    eq(histogram([1, 5, 9, 3, 0, 1, 2, 0, 1, 0, 2, 5, 0, 5, 2, 0], 10), [5, 3, 3, 1, 0, 3, 0, 0, 0, 1])
    eq(histogram([1, 0, 1, 0, 1, 0, 1, 0, 1], 10), [4, 5, 0, 0, 0, 0, 0, 0, 0, 0])


def test_histogram_empty_list_gives_zeros():
    eq(histogram([], 4), [0, 0, 0, 0])


def test_histogram_last_value_of_the_range():
    eq(histogram([2, 2, 2], 3), [0, 0, 3])


def test_histogram_has_exactly_size_cells():
    eq(len(histogram([0, 1], 7)), 7)


def test_the_list_is_read_only_once():
    L = Spy([i % 10 for i in range(4000)])
    H = histogram(L, 10)
    eq(H, [400] * 10)
    fits(L.reads, 2 * 4000 + 4, "list elements read for n = 4000 (about 2 reads per element is the limit: one loop, no second pass)")


def test_big_input_is_fast():
    L = [i % 50 for i in range(200000)]
    H = histogram(L, 50)
    eq(H[7], 4000)


def test_input_is_not_modified():
    L = [3, 1, 3]
    before = list(L)
    histogram(L, 4)
    unchanged(before, L)


def test_bonus_cumulative():
    eq(cumulative([5, 3, 3, 1]), [5, 8, 11, 12])
    eq(cumulative([]), [])
    eq(cumulative([0, 0, 2]), [0, 0, 2])
def test_one_loop_reads_the_list():
    check(loops_over(EX, "histogram") <= 1, "read L with ONE loop: no second pass over L is needed")


def test_bonus_cumulative_is_a_new_list_and_input_untouched():
    H = [5, 3, 3, 1]
    C = cumulative(H)
    unchanged([5, 3, 3, 1], H, "histogram H")
    check(C is not H, "cumulative must return a NEW list")

'''

HINTS = [
    r'''
    new_list: start with an empty list and append `val`, n times.
    histogram: first create the table of `size` counters, all at 0 (that is what
    new_list is for). Then walk through L once.
    ''',
    r'''
    The key insight: the VALUE of a book is the POSITION of its counter.
    When you meet the value v, increase H[v] by one. No search, no comparison.
        H = new_list(size, 0)
        for i in range(len(L)):
            ...        # increase the right counter
    ''',
    r'''
    def new_list(n, val):
        result = []
        for i in range(n):
            result.append(val)
        return result

    def histogram(L, size):
        H = new_list(size, 0)
        for i in range(len(L)):
            H[L[i]] = H[L[i]] + 1
        return H
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • TABLE LOOKUP: a value is used directly as an INDEX. This single idea powers
    counting sort, bucket tricks, and nearly every "count how many of each"
    problem. (Info-sup 2017 / 2020: hist, in the digits case: size 10.)
  • Building a list with a loop and append. (In Python you may know `[0] * n`:
    it's a list operator, forbidden in the exams. Now you know how it works.)
  • Why new_list matters: each call returns a DIFFERENT list. Keep this in mind
    for matrices in Chapter 7: building a grid with the same row repeated is a
    famous bug, because all the rows are the SAME list.

TRICKS TO KEEP
  • Size the table by the range of values, not by the number of elements.
  • The number of counters is `size`; the number of reads is `len(L)`: the cost is
    O(n + size). When `size` is huge compared to n, a histogram is wasteful.

COMPLEXITY
  • Time O(n + size), memory O(size). Compare with calling count() for each of
    the `size` values: O(n x size).

NEXT: the same table, with characters instead of numbers.
'''

TEACHER = dict(
    source="exam 2017/2020 `hist`; TD1 2.1 `new_list`, 2.2 histogram",
    level=3, minutes=12,
    trains="value as index, table of counters, fresh lists",
    notes=r'''
Essential: this is the idea behind counting sort (ex 14) and the majority exercise (ex 34). The toolbox note about [0]*n will be relevant for matrices.
''',
)
