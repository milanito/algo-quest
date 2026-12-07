ID = 35
SLUG = "skyline"
TITLE = "The rain and the skyline"
CHAPTER = 8

STORY = r'''
It rains on the rooftops of the Great Library. The roofs form a skyline of towers of
different heights; water gets trapped between them. Ada also wants to hang the biggest
possible banner between the towers. Two problems, one skyline, a very clever idea.
'''

MISSION = r'''
H is a list of heights (integers >= 0), each tower has width 1. H may be empty (the answer is 0
for both functions).

  trapped_water(H)    after the rain, how many units of water stay between the towers?
                      The water above a tower is limited by the highest tower on its left
                      AND the highest tower on its right: min(left, right) - height, if
                      positive. (Write your own min; no min() allowed.)
                      Must handle 100 000 towers: no double loop!
  largest_banner(H)   the area of the largest rectangle that fits under the skyline: pick a
                      run of consecutive towers, the banner height is the smallest height
                      in the run, the width the length of the run. Must handle 20 000
                      towers: O(n²) is too slow, use a STACK of indexes.
'''

EXAMPLES = r'''
>>> trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
6
>>> trapped_water([3, 0, 3])
3
>>> largest_banner([2, 1, 5, 6, 2, 3])
10
>>> largest_banner([4])
4
'''

LINK = r'''
trapped_water is "best on the left" and "best on the right": two passes with running
maxima (like ex 04), then combine. largest_banner uses the stack of ex 30/31 in a
smart way and the sliding-boundaries idea of ex 11.
'''

TEAM = r'''
trapped_water: for a single tower i, what two numbers do you need? Compute them for all
towers of the example on paper. Do you need a table of size n for each, or can ONE of them
become a running variable?
largest_banner: for the tower of height 5 in the example, how far can a banner of height 5
extend to the left and to the right? Which towers stop it?
'''

SOLO = r'''
BONUS  trapped_water_one_pass(H): the water in O(1) extra memory, with two indexes
(left and right) moving toward each other and two running maxima.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your new_list from exercise 12
new_list = previous(12, "new_list")


def trapped_water(H):
    """Units of water trapped between the towers of H."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def largest_banner(H):
    """Area of the largest rectangle under the skyline H."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def trapped_water_one_pass(H):
    """BONUS: the same as trapped_water with O(1) extra memory."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

new_list = previous(12, "new_list")


def trapped_water(H):
    n = len(H)
    if n == 0:
        return 0
    left = new_list(n, 0)
    left[0] = H[0]
    for i in range(1, n):
        if H[i] > left[i - 1]:
            left[i] = H[i]
        else:
            left[i] = left[i - 1]
    right_best = 0
    total = 0
    for i in range(n - 1, -1, -1):
        if H[i] > right_best:
            right_best = H[i]
        limit = right_best
        if left[i] < right_best:
            limit = left[i]
        total = total + limit - H[i]
    return total


def largest_banner(H):
    best = 0
    stack = []
    for i in range(len(H) + 1):
        h = 0
        if i < len(H):
            h = H[i]
        while len(stack) > 0 and H[stack[len(stack) - 1]] >= h:
            height = H[stack.pop()]
            if len(stack) == 0:
                width = i
            else:
                width = i - stack[len(stack) - 1] - 1
            if height * width > best:
                best = height * width
        stack.append(i)
    return best


def trapped_water_one_pass(H):
    i = 0
    j = len(H) - 1
    best_left = 0
    best_right = 0
    total = 0
    while i < j:
        if H[i] < H[j]:
            if H[i] > best_left:
                best_left = H[i]
            else:
                total = total + best_left - H[i]
            i = i + 1
        else:
            if H[j] > best_right:
                best_right = H[j]
            else:
                total = total + best_right - H[j]
            j = j - 1
    return total
'''

TESTS = r'''
import random

trapped_water = fn(EX, "trapped_water")
largest_banner = fn(EX, "largest_banner")
trapped_water_one_pass = fn(EX, "trapped_water_one_pass")


def brute_water(H):
    t = 0
    for i in range(len(H)):
        t += max(0, min(max(H[:i + 1]), max(H[i:])) - H[i])
    return t


def brute_banner(H):
    best = 0
    for i in range(len(H)):
        m = H[i]
        for j in range(i, len(H)):
            m = min(m, H[j])
            best = max(best, m * (j - i + 1))
    return best


def test_water_examples():
    eq(trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
    eq(trapped_water([3, 0, 3]), 3)
    eq(trapped_water([4, 2, 0, 3, 2, 5]), 9)
    eq(trapped_water([]), 0)
    eq(trapped_water([5]), 0)
    eq(trapped_water([1, 2, 3, 4]), 0)
    eq(trapped_water([4, 3, 2, 1]), 0)


def test_water_random():
    rnd = random.Random(35)
    for _ in range(120):
        H = [rnd.randint(0, 9) for _ in range(rnd.randint(0, 14))]
        eq(trapped_water(list(H)), brute_water(H) if H else 0)


def test_water_big():
    H = [3, 0] * 50000
    eq(trapped_water(H), 3 * 49999)


def test_water_keeps_input():
    H = [3, 0, 3]
    trapped_water(H)
    unchanged([3, 0, 3], H)


def test_banner_examples():
    eq(largest_banner([2, 1, 5, 6, 2, 3]), 10)
    eq(largest_banner([4]), 4)
    eq(largest_banner([]), 0)
    eq(largest_banner([2, 4]), 4)
    eq(largest_banner([6, 2, 5, 4, 5, 1, 6]), 12)
    eq(largest_banner([0, 0]), 0)
    eq(largest_banner([3, 3, 3, 3]), 12)


def test_banner_random():
    rnd = random.Random(36)
    for _ in range(120):
        H = [rnd.randint(0, 9) for _ in range(rnd.randint(0, 14))]
        eq(largest_banner(list(H)), brute_banner(H))


def test_banner_big_staircase_is_fast():
    n = 20000
    H = list(range(1, n + 1))
    eq(largest_banner(H), brute_banner_fast(H))


def brute_banner_fast(H):
    # best rectangle of an increasing staircase: max over i of H[i] * (n - i)
    n = len(H)
    return max(H[i] * (n - i) for i in range(n))


def test_banner_big_random_is_fast():
    rnd = random.Random(9)
    H = [rnd.randint(0, 1000) for _ in range(20000)]
    got = largest_banner(H)
    check(got >= max(H), "the answer can't be smaller than the tallest single tower")


def test_bonus_one_pass():
    eq(trapped_water_one_pass([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
    eq(trapped_water_one_pass([]), 0)
    eq(trapped_water_one_pass([4, 2, 0, 3, 2, 5]), 9)
    rnd = random.Random(1)
    for _ in range(50):
        H = [rnd.randint(0, 9) for _ in range(rnd.randint(1, 14))]
        eq(trapped_water_one_pass(list(H)), brute_water(H))
'''

HINTS = [
    r'''
    trapped_water: the water above tower i is min(best_left, best_right) - H[i], where
    best_left is the highest tower among H[0..i] and best_right among H[i..end]. Fill a table
    left[i] with a first pass; then walk from the right keeping a running maximum.
    ''',
    r'''
    largest_banner: keep a STACK of indexes of towers whose heights are INCREASING. When the
    current height h is lower than (or equal to) the height of the tower on top, that tower
    cannot extend further right: pop it, compute its banner. Its height is H[popped]; its
    width goes from the new top of the stack (exclusive) up to i (exclusive); if the stack is
    empty the banner starts at 0. Add a final fake tower of height 0 to flush the stack.
    ''',
    r'''
    def largest_banner(H):
        best = 0
        stack = []
        for i in range(len(H) + 1):
            h = 0
            if i < len(H):
                h = H[i]
            while len(stack) > 0 and H[stack[len(stack) - 1]] >= h:
                height = H[stack.pop()]
                if len(stack) == 0:
                    width = i
                else:
                    width = i - stack[len(stack) - 1] - 1
                if height * width > best:
                    best = height * width
            stack.append(i)
        return best
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • PREFIX AND SUFFIX maxima: a quantity that depends on "everything to the left" and
    "everything to the right" is computed with two passes and a table (or two running
    variables).
  • The MONOTONIC STACK: a stack kept in increasing order. Each element is pushed once
    and popped once, so the total work is O(n) even though there is a loop inside the loop.
  • A sentinel (a fake last tower of height 0) removes the special "flush at the end" case.
  • Choosing the right INVARIANT is more than half of the solution.

TRICKS TO KEEP
  • Count amortised cost by total pushes and pops, not by the nested loop structure.
  • When a brute force is O(n²) (every pair of borders), ask: for each element, which are
    the closest elements that stop it on each side? A monotonic stack answers it in O(n).

COMPLEXITY
  • trapped_water: O(n) time, O(n) memory (two pointers: O(1)).
  • largest_banner: O(n) time, O(n) memory.
'''

TEACHER = dict(
    source="classic (trapping rain water, largest rectangle in a histogram)",
    level=8, minutes=35,
    trains="prefix/suffix maxima, monotonic stack, amortised analysis, sentinel",
    notes=r'''
Very hard for first-years: expect only the strongest groups to reach largest_banner. The bonus (two pointers) is a separate beautiful argument.
''',
)
