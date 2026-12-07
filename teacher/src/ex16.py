ID = 16
SLUG = "hailstone"
TITLE = "Hailstones"
CHAPTER = 4

STORY = r'''
In the Numbers Wing, a strange rule makes numbers bounce like hailstones in a
storm: if the number is even, halve it; if it is odd, triple it and add one.
Nobody on Earth knows whether it ALWAYS ends at 1. Ada wants to watch some fall.
'''

MISSION = r'''
For n >= 1 the hailstone sequence starts at n and repeats:
   even -> n // 2        odd -> 3 * n + 1
until it reaches 1 (the sequence includes both n and the final 1).

  hailstone(n)          the list of the whole sequence.
  hailstone_length(n)   how many numbers it contains (without building a list).
  hailstone_peak(n)     the highest value reached. Reuse min_max_positions (ex 04: it
                        returns the pair (position of the min, position of the max))
                        on the list from hailstone.
  longest_hailstone(N)  the starting number in [1, N] with the longest sequence
                        (the smallest one on a tie).
'''

EXAMPLES = r'''
>>> hailstone(6)
[6, 3, 10, 5, 16, 8, 4, 2, 1]
>>> hailstone(1)
[1]
>>> hailstone_length(7)
17
>>> hailstone_peak(7)
52
>>> longest_hailstone(10)
9
'''

LINK = r'''
min_max_positions (ex 04) finds the peak. The champion-with-tie-rule pattern
(ex 13) finds the best starting number. Each function builds on the previous one.
'''

TEAM = r'''
Predict by hand the sequence of 7. Who found the peak first? Then discuss: why
does `while n != 1` terminate for every number you tested but you cannot PROVE it
does for all? What does it mean for an algorithm to be correct without
a termination proof?
'''

SOLO = r'''
BONUS  steps_to_reach(n, target): number of steps before the sequence of n first
hits `target`, or -1 if it never does (stop as soon as you reach 1, but a target
of 1 IS reachable). Examples: steps_to_reach(6, 16) is 4, steps_to_reach(6, 6) is 0,
steps_to_reach(6, 1) is 8, steps_to_reach(6, 7) is -1.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your earlier work
min_max_positions = previous(4, "min_max_positions")


def hailstone(n):
    """The whole hailstone sequence of n, ending at 1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def hailstone_length(n):
    """Number of terms of the sequence (no list allowed here)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def hailstone_peak(n):
    """Highest value of the sequence of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def longest_hailstone(N):
    """Smallest start in [1, N] whose sequence is the longest."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def steps_to_reach(n, target):
    """BONUS: steps before target appears in the sequence of n, else -1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

min_max_positions = previous(4, "min_max_positions")


def hailstone(n):
    result = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        result.append(n)
    return result


def hailstone_length(n):
    cpt = 1
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        cpt = cpt + 1
    return cpt


def hailstone_peak(n):
    S = hailstone(n)
    (imin, imax) = min_max_positions(S)
    return S[imax]


def longest_hailstone(N):
    best = 1
    best_len = 1
    for n in range(2, N + 1):
        l = hailstone_length(n)
        if l > best_len:
            best = n
            best_len = l
    return best


def steps_to_reach(n, target):
    steps = 0
    while n != target:
        if n == 1:
            return -1
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps = steps + 1
    return steps
'''

TESTS = r'''
hailstone = fn(EX, "hailstone")
hailstone_length = fn(EX, "hailstone_length")
hailstone_peak = fn(EX, "hailstone_peak")
longest_hailstone = fn(EX, "longest_hailstone")
steps_to_reach = fn(EX, "steps_to_reach")


def test_hailstone_sequences():
    eq(hailstone(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])
    eq(hailstone(1), [1])
    eq(hailstone(2), [2, 1])
    eq(hailstone(3), [3, 10, 5, 16, 8, 4, 2, 1])
    for x in hailstone(6):
        check(type(x) is int, "every term must be an integer (%r is a %s): use // 2, not / 2" % (x, type(x).__name__))


def test_length():
    eq(hailstone_length(1), 1)
    eq(hailstone_length(6), 9)
    eq(hailstone_length(7), 17)
    eq(hailstone_length(27), 112)


def test_length_of_a_very_long_sequence():
    eq(hailstone_length(837799), 525)


def test_peak():
    eq(hailstone_peak(1), 1)
    eq(hailstone_peak(6), 16)
    eq(hailstone_peak(7), 52)
    eq(hailstone_peak(27), 9232)


def test_longest():
    eq(longest_hailstone(1), 1)
    eq(longest_hailstone(10), 9)
    eq(longest_hailstone(30), 27)
    eq(longest_hailstone(1000), 871)


def test_bonus_steps_to_reach():
    eq(steps_to_reach(6, 16), 4)
    eq(steps_to_reach(6, 6), 0)
    eq(steps_to_reach(6, 1), 8)
    eq(steps_to_reach(6, 7), -1)
def test_hailstone_length_builds_no_list():
    check("hailstone" not in calls_in(EX, "hailstone_length"),
          "hailstone_length must not call hailstone (that builds the whole list): count with a variable")
    check(not creates_list(EX, "hailstone_length"),
          "hailstone_length must use a counter, not a list: no [] / append allowed inside it")


def test_longest_ties_and_bounds():
    eq(longest_hailstone(19), 18)   # 18 and 19 both have 21 terms: the smallest start wins
    eq(longest_hailstone(7), 7)     # N itself must be tried
    eq(longest_hailstone(9), 9)

def test_longest_small_bounds():
    eq(longest_hailstone(1), 1)
    eq(longest_hailstone(2), 2)
    eq(longest_hailstone(3), 3)

'''

HINTS = [
    r'''
    A loop `while n != 1:` applies the rule once per turn. For hailstone, start the
    result list with n and append each new value.
    ''',
    r'''
    hailstone_length: same loop, but with a counter instead of a list (it starts
    at 1 because n itself counts).
    hailstone_peak: build the list, then ask min_max_positions for the position
    of the maximum.
    longest_hailstone: try every start from 2 to N and keep the best length so far;
    replace it only if STRICTLY longer, so the smallest start wins ties.
    ''',
    r'''
    def hailstone(n):
        result = [n]
        while n != 1:
            if n % 2 == 0:
                n = n // 2
            else:
                n = 3 * n + 1
            result.append(n)
        return result

    def hailstone_peak(n):
        S = hailstone(n)
        (imin, imax) = min_max_positions(S)
        return S[imax]
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • A loop whose number of turns is NOT known in advance and has no guarantee
    of ending: the Collatz conjecture is still unproven! Your loop is a
    "while", never a "for".
  • Three ways to look at the same process: keep everything (list), keep a count,
    keep an extreme. Choosing the lightest memory that answers the question.
  • Reuse in a loop (longest_hailstone calls hailstone_length N times).

TRICKS TO KEEP
  • Do not build a list when a counter is enough: memory goes from O(length) to O(1).
  • Hidden cost: longest_hailstone does about N x (average length) steps. For a
    large N one can memorise lengths already computed (a table: ex 12 style!).

COMPLEXITY
  • hailstone_length: number of terms, no known closed bound.
'''

TEACHER = dict(
    source="classic; used in TD lists & loops",
    level=3, minutes=12,
    trains="while loops of unknown length, memory vs counter, champion pattern",
    notes=r'''
Timeout default (6s) is fine for 837799 (525 terms). A great moment to mention the open conjecture.
''',
)
