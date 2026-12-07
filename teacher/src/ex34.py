ID = 34
SLUG = "best_run"
TITLE = "Gold in the data"
CHAPTER = 8

STORY = r'''
The Forbidden Wing keeps a long ledger of daily gains and losses of the Library. Ada
wants two secrets from it: which stretch of days made the most money, and whether one
reader came so often that he was present for MORE THAN HALF of all visits.
'''

MISSION = r'''
Write three functions (the list is never modified):

  max_run_sum(L)       L is a non-empty list of integers (positive or negative). Return the
                       largest sum of a NON-EMPTY run of consecutive elements.
                       It must take ONE pass: the tests use 200 000 elements.
  majority_slow(L)     the value appearing MORE THAN half of len(L) times (2 * count > len(L)), or None if there is
                       none. Slow version allowed: use count from ex 01. (Values are
                       integers, any size.)
  majority(L)          the same answer, but in ONE pass, WITHOUT any table and with only
                       O(1) extra memory (Boyer-Moore). A second pass to confirm is allowed.
'''

EXAMPLES = r'''
>>> max_run_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])     # 4 - 1 + 2 + 1
6
>>> max_run_sum([-5, -2, -9])
-2
>>> majority([3, 1, 3, 3, 2, 3, 3])
3
>>> majority([1, 2, 3, 1, 2, 3])
None
'''

LINK = r'''
Chapter 2's two pointers (consecutive_sum, ex 11) found a run with a given sum when
values were >= 0. Now values are negative too, so the window trick fails: you need
a new invariant. And majority_slow is count (ex 01) in a loop; the quick one needs a
real idea.
'''

TEAM = r'''
max_run_sum: let best_ending_here be the best sum of a run that ENDS exactly at the
current cell. How is it computed from the previous cell's value? When is it better
to start a fresh run? Trace it on the example on the whiteboard.
majority: imagine a vote where two different people cancel each other out. What is
left at the end, if a majority exists?
'''

SOLO = r'''
BONUS  max_run_bounds(L): the pair (start, end) of indexes (end included) of the first
run that has the maximum sum (smallest start, then smallest end on ties).
Careful: a run whose sum is exactly 0 can still be extended to the left of a bigger
start, so [0, 5] gives (0, 1), not (1, 1).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your count from exercise 1: count(x, L)
count = previous(1, "count")


def max_run_sum(L):
    """Largest sum of a non-empty run of consecutive elements, in one pass."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def majority_slow(L):
    """The value that appears more than half of len(L) times, else None. Use count."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def majority(L):
    """Same as majority_slow, with O(1) memory and two passes at most."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def max_run_bounds(L):
    """BONUS: (start, end) of the first maximum-sum run."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

count = previous(1, "count")


def max_run_sum(L):
    best = L[0]
    ending_here = L[0]
    for i in range(1, len(L)):
        if ending_here > 0:
            ending_here = ending_here + L[i]
        else:
            ending_here = L[i]
        if ending_here > best:
            best = ending_here
    return best


def majority_slow(L):
    for i in range(len(L)):
        if 2 * count(L[i], L) > len(L):
            return L[i]
    return None


def majority(L):
    candidate = None
    votes = 0
    for i in range(len(L)):
        if votes == 0:
            candidate = L[i]
            votes = 1
        elif L[i] == candidate:
            votes = votes + 1
        else:
            votes = votes - 1
    cpt = 0
    for i in range(len(L)):
        if L[i] == candidate:
            cpt = cpt + 1
    if 2 * cpt > len(L):
        return candidate
    return None


def max_run_bounds(L):
    best = L[0]
    best_start = 0
    best_end = 0
    ending_here = L[0]
    start = 0
    for i in range(1, len(L)):
        if ending_here >= 0:
            ending_here = ending_here + L[i]
        else:
            ending_here = L[i]
            start = i
        if ending_here > best:
            best = ending_here
            best_start = start
            best_end = i
    return (best_start, best_end)
'''

TESTS = r'''
import random

max_run_sum = fn(EX, "max_run_sum")
majority_slow = fn(EX, "majority_slow")
majority = fn(EX, "majority")
max_run_bounds = fn(EX, "max_run_bounds")


def brute_max(L):
    best = None
    for i in range(len(L)):
        t = 0
        for j in range(i, len(L)):
            t += L[j]
            if best is None or t > best:
                best = t
    return best


def test_max_run_examples():
    eq(max_run_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
    eq(max_run_sum([-5, -2, -9]), -2)
    eq(max_run_sum([7]), 7)
    eq(max_run_sum([-7]), -7)
    eq(max_run_sum([1, 2, 3]), 6)
    eq(max_run_sum([5, -9, 6]), 6)
    eq(max_run_sum([5, -1, 5]), 9)


def test_max_run_random_against_brute_force():
    rnd = random.Random(34)
    for _ in range(150):
        L = [rnd.randint(-8, 8) for _ in range(rnd.randint(1, 15))]
        eq(max_run_sum(list(L)), brute_max(L))


def test_max_run_big_input_in_one_pass():
    rnd = random.Random(2)
    L = [rnd.randint(-5, 6) for _ in range(200000)]
    best = cur = L[0]
    for v in L[1:]:
        cur = max(cur + v, v)
        best = max(best, cur)
    eq(max_run_sum(L), best)


def test_max_run_reads_each_cell_a_bounded_number_of_times():
    L = Spy([1, -2, 3, 4, -1] * 2000)
    max_run_sum(L)
    fits(L.reads, 6 * len(L), "list elements read")


def test_majority_slow():
    eq(majority_slow([3, 1, 3, 3, 2, 3, 3]), 3)
    eq(majority_slow([1, 2, 3, 1, 2, 3]), None)
    eq(majority_slow([5]), 5)
    eq(majority_slow([1, 1, 2, 2]), None)
    eq(majority_slow([]), None)


def test_majority():
    eq(majority([3, 1, 3, 3, 2, 3, 3]), 3)
    eq(majority([1, 2, 3, 1, 2, 3]), None)
    eq(majority([5]), 5)
    eq(majority([1, 1, 2, 2]), None)
    eq(majority([]), None)
    eq(majority([1, 2, 1]), 1)
    eq(majority([2, 2, 1, 1, 1, 2, 2]), 2)


def test_majority_tricky_candidate_without_majority():
    eq(majority([1, 1, 2, 3, 4]), None)
    eq(majority([4, 1, 1, 2, 3, 1]), None)


def test_majority_random():
    rnd = random.Random(8)
    for _ in range(150):
        L = [rnd.randint(0, 2) for _ in range(rnd.randint(0, 15))]
        expected = None
        for v in set(L):
            if 2 * L.count(v) > len(L):
                expected = v
        eq(majority(list(L)), expected)


def test_majority_big_and_fast():
    L = [i % 7 for i in range(70000)] + [3] * 60000
    eq(majority(L), 3)


def test_majority_in_two_passes():
    L = Spy([1, 2, 3] * 1000 + [7] * 5000)
    majority(L)
    fits(L.reads, 2 * len(L) + 8, "list elements read")


def test_majority_input_unchanged():
    L = [1, 1, 2]
    majority(L)
    unchanged([1, 1, 2], L)


def test_bonus_bounds():
    eq(max_run_bounds([-2, 1, -3, 4, -1, 2, 1, -5, 4]), (3, 6))
    eq(max_run_bounds([-5, -2, -9]), (1, 1))
    eq(max_run_bounds([5]), (0, 0))
    eq(max_run_bounds([1, -1, 1]), (0, 0))
    eq(max_run_bounds([0, 5]), (0, 1))
    eq(max_run_bounds([0, 0]), (0, 0))
    eq(max_run_bounds([3, -3, 3]), (0, 0))
    eq(max_run_bounds([-1, 0, 0, 5, -9]), (1, 3))
'''

HINTS = [
    r'''
    max_run_sum: walk through the list keeping `ending_here` = best sum of a run that
    ends exactly at the current cell. It is either the current cell alone (when the
    previous best run was not positive, it can only hurt you) or the previous run
    extended by the current cell. Keep the best value ever seen in another variable.
    ''',
    r'''
    majority_slow: for each element, count its occurrences (count from ex 01); if more than
    half of len(L), return it.
    majority: keep ONE candidate and a counter `votes`. For each element: if votes is 0,
    it becomes the candidate with 1 vote; else if it equals the candidate, one more vote;
    otherwise one vote disappears (two different values cancel). At the end, the candidate
    is the only possible majority — verify it with a second pass (count it!).
    ''',
    r'''
    def max_run_sum(L):
        best = L[0]
        ending_here = L[0]
        for i in range(1, len(L)):
            if ending_here > 0:
                ending_here = ending_here + L[i]
            else:
                ending_here = L[i]
            if ending_here > best:
                best = ending_here
        return best

    def majority(L):
        candidate = None
        votes = 0
        for i in range(len(L)):
            if votes == 0:
                candidate = L[i]
                votes = 1
            elif L[i] == candidate:
                votes = votes + 1
            else:
                votes = votes - 1
        cpt = 0
        for i in range(len(L)):
            if L[i] == candidate:
                cpt = cpt + 1
        if 2 * cpt > len(L):
            return candidate
        return None
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • DYNAMIC PROGRAMMING in its lightest form: the best answer ending here is computed
    from the best answer ending at the previous cell. One variable replaces a table.
  • A CANCELLATION argument for majority: pairing off different elements leaves the
    majority element alive. A tiny piece of mathematics replaces a whole table of counters.
  • Correctness by a clearly stated invariant: "ending_here is the best sum of a run
    ending at i; best is the best over all i so far".

TRICKS TO KEEP
  • When the naive solution is O(n²) (all runs), look for a DEFINITION of the sub-answer
    that depends only on the previous cell: that makes it O(n).
  • Boyer-Moore only gives a CANDIDATE: without a verification pass it would answer 4 on
    [1, 1, 2, 3, 4], where nobody is a majority.
  • all-negative lists: do not initialise `best` with 0, or you answer "empty run".

COMPLEXITY
  • max_run_sum and majority: O(n) time, O(1) memory.
'''

TEACHER = dict(
    source="classic (maximum subarray, majority vote); extends consecutive_sum",
    level=7, minutes=25,
    trains="DP on a sequence, invariants, cancellation argument, verification pass",
    notes=r'''
Two classic gems in one exercise. The all-negative test catches best = 0 initialisation. The tricky-candidate test catches Boyer-Moore without verification.
''',
)
