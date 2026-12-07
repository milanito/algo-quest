ID = 11
SLUG = "consecutive_sum"
TITLE = "The reading marathon"
CHAPTER = 2

STORY = r'''
The reading club has a challenge: "Pick a row of CONSECUTIVE books on the shelf
whose page counts add up to exactly S pages." Easy on a 5-book shelf. But the
Great Library has forty thousand books per corridor...
'''

MISSION = r'''
Write   consecutive_sum(L, S)   which returns True if the list L contains a run
of consecutive elements whose sum is exactly S (S > 0). L only contains integers
>= 0 (a book may have 0 pages: a bookmark). L is not modified.

It must also be FAST: the tests give you 40 000 elements and only a few seconds.
(Trying every run of consecutive elements will be much too slow...)
'''

EXAMPLES = r'''
>>> consecutive_sum([3, 1, 4, 2, 4], 10)     # 3 + 1 + 4 + 2
True
>>> consecutive_sum([3, 7, 6], 6)
True
>>> consecutive_sum([3, 7, 6], 9)
False
>>> consecutive_sum([], 6)
False
'''

LINK = r'''
Looks like a new topic, but the loop idea is the "walk with an index and decide
what to do at each step" of the previous exercises — with TWO indices this time
(the left end and the right end of the run). Keep this two-pointers idea: it
reappears in merging sorted lists (ex 21) and in the final bosses.
'''

TEAM = r'''
First version, on paper: for each start, extend the run until the sum is too big
or equal to S. How many additions for a list of n ones and S = n + 1? Now:
since all values are >= 0, when your run is already too heavy, what could you do
that you did NOT do in your first version? Find it before coding.
'''

SOLO = r'''
BONUS  max_window_sum(L, k): the largest sum of k consecutive elements of L
(-1 if L has fewer than k elements). Solve it in ONE pass: when the window slides
one step right, one element enters and one element leaves.
'''

ALLOW = []

STARTER = r'''
def consecutive_sum(L, S):
    """True if some run of consecutive elements of L sums to S exactly (S > 0)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def max_window_sum(L, k):
    """BONUS: biggest sum of k consecutive elements, or -1 if len(L) < k."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def consecutive_sum(L, S):
    left = 0
    total = 0
    for right in range(len(L)):
        total = total + L[right]
        while total > S:
            total = total - L[left]
            left = left + 1
        if total == S:
            return True
    return False


def max_window_sum(L, k):
    if len(L) < k or k <= 0:
        return -1
    window = 0
    for i in range(k):
        window = window + L[i]
    best = window
    for i in range(k, len(L)):
        window = window + L[i] - L[i - k]
        if window > best:
            best = window
    return best
'''

TESTS = r'''
import random

consecutive_sum = fn(EX, "consecutive_sum")
max_window_sum = fn(EX, "max_window_sum")


def brute(L, S):
    for i in range(len(L)):
        t = 0
        for j in range(i, len(L)):
            t += L[j]
            if t == S:
                return True
    return False


def test_exam_examples():
    eq(consecutive_sum([3, 1, 4, 2, 4], 10), True)
    eq(consecutive_sum([3, 7, 6], 6), True)
    eq(consecutive_sum([], 6), False)
    eq(consecutive_sum([3, 7, 6], 9), False)


def test_whole_list_and_single_element():
    eq(consecutive_sum([2, 3, 5], 10), True)
    eq(consecutive_sum([4], 4), True)
    eq(consecutive_sum([4], 5), False)


def test_with_zeros():
    eq(consecutive_sum([0, 0, 5, 0], 5), True)
    eq(consecutive_sum([5, 0, 0, 3], 8), True)
    eq(consecutive_sum([0, 0, 0], 1), False)
    eq(consecutive_sum([3, 0, 0, 4], 7), True)


def test_run_at_the_end_and_at_the_start():
    eq(consecutive_sum([9, 9, 1, 2, 3], 6), True)
    eq(consecutive_sum([1, 2, 3, 9, 9], 6), True)


def test_gap_not_allowed():
    eq(consecutive_sum([5, 100, 5], 10), False)


def test_agrees_with_brute_force_on_random_lists():
    rnd = random.Random(2024)
    for _ in range(300):
        L = [rnd.randint(0, 6) for _ in range(rnd.randint(0, 12))]
        S = rnd.randint(1, 20)
        eq(consecutive_sum(list(L), S), brute(L, S))


def test_fast_enough_on_forty_thousand_elements():
    L = [1] * 40000
    eq(consecutive_sum(L, 40001), False)
    eq(consecutive_sum(L, 39999), True)


def test_fast_enough_on_mixed_values():
    rnd = random.Random(7)
    L = [rnd.randint(0, 3) for _ in range(40000)]
    eq(consecutive_sum(L, 10 ** 9), False)


def test_list_is_not_modified():
    L = [1, 2, 3, 4]
    before = list(L)
    consecutive_sum(L, 5)
    unchanged(before, L)


def test_bonus_max_window_sum():
    eq(max_window_sum([1, 3, 2, 6, 1, 1], 3), 11)
    eq(max_window_sum([5], 1), 5)
    eq(max_window_sum([1, 2], 3), -1)
    eq(max_window_sum([1, 2, 3], 2), 5)
    eq(max_window_sum([9, 1, 1], 2), 10)
    eq(max_window_sum([1, 1, 9], 1), 9)
    eq(max_window_sum([1, 1, 9], 3), 11)
    rnd = random.Random(1)
    L = [rnd.randint(-5, 9) for _ in range(30)]
    best = max(sum(L[i:i + 4]) for i in range(len(L) - 3))
    eq(max_window_sum(L, 4), best)
    big = [1] * 40000
    eq(max_window_sum(big, 20000), 20000)
def test_bonus_window_as_long_as_the_list():
    eq(max_window_sum([1, 2, 3], 3), 6)
    eq(max_window_sum([5], 1), 5)
    eq(max_window_sum([-3, -1], 2), -4)

'''

HINTS = [
    r'''
    Keep a "window" [left, right] and its running total. Because no value is
    negative, ADDING an element never decreases the total and REMOVING one never
    increases it. That monotonic behaviour is what lets you avoid starting over.
    ''',
    r'''
    Move `right` one step at a time (for right in range(len(L))): add L[right] to
    the total. While the total is TOO BIG (> S), remove L[left] from the total and
    move left forward. After that, if the total equals S you are done: True.
    If you finish the loop without any success: False.
    ''',
    r'''
    def consecutive_sum(L, S):
        left = 0
        total = 0
        for right in range(len(L)):
            total = total + L[right]
            while total > S:
                total = total - L[left]
                left = left + 1
            if total == S:
                return True
        return False

    Each element is added once and removed at most once: 2n operations in total.
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The SLIDING WINDOW / TWO POINTERS technique: both ends only ever move
    forward, so the total work is linear even though there are two nested loops.
  • Using a property of the data (values >= 0) to discard work. Without it
    (negative numbers) the shortcut is wrong and you need prefix sums instead.
    (Info-sup 2021: Somme consécutive, 4.5 points — the brute force earns less.)

TRICKS TO KEEP
  • "n²" is not a sin on a 5-element list, but the grader gives you 40 000
    elements. Always ask: what is the size of the input? n² of 40 000 is 1.6
    billion operations — minutes. n is 40 thousand — instant.
  • To count the real cost of two nested loops, count how many times the INNER
    BODY runs in total, not how many loops you see.

COMPLEXITY
  • Brute force: O(n²). Two pointers: O(n), memory O(1).
  • Same idea for max_window_sum: add the newcomer, subtract the leaver.
'''

TEACHER = dict(
    source="exam 2021-01 ex4 `consecutive_sum`",
    level=5, minutes=20,
    trains="two pointers / sliding window, using data properties, n² vs n",
    notes=r'''
Timeouts on 40000 elements catch the O(n²) solutions: that is the lesson. Let them first write brute force, then ask them to optimise (they know it will be tested).
''',
)
