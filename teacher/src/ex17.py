ID = 17
SLUG = "happy_numbers"
TITLE = "Caught in a loop"
CHAPTER = 4

STORY = r'''
Some numbers are happy: repeat "replace the number by the sum of the squares of
its digits" and you end at 1. The others circle forever. Ada needs a detector
that knows when it is walking in circles.
'''

MISSION = r'''
For n >= 1 let  step(n) = sum of the squares of the digits of n
(step(19) = 1*1 + 9*9 = 82).

  step(n)           as defined above. Use int_to_digits (ex 15).
  is_happy(n)       True if repeating step from n reaches 1.
                    Careful: the others loop forever, you must DETECT it.
                    Use a table of booleans (new_list from ex 12) to remember the
                    values already seen. Fact: for n < 10**9, step(n) < 1000 and
                    all later values stay under 1000, so a table of 1000 cells is enough
                    (apply step once BEFORE using the table).
  happy_below(N)    the list of happy numbers in [1, N].
'''

EXAMPLES = r'''
>>> step(19)
82
>>> is_happy(19)        # 19 -> 82 -> 68 -> 100 -> 1
True
>>> is_happy(4)         # 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4 ...
False
>>> happy_below(30)
[1, 7, 10, 13, 19, 23, 28]
'''

LINK = r'''
int_to_digits (ex 15) splits numbers; new_list (ex 12) builds the "already seen"
table. The same "remember what you have visited" idea will be used for
graphs-like problems (ex 30) later on.
'''

TEAM = r'''
Why must the sequence enter a cycle if it does not reach 1? (Think: how many
values below 1000 exist?) Which value can you stop on, 1 or any repeated value?
Explain it in one sentence to the teammate on your left.
'''

SOLO = r'''
BONUS  cycle_length(n): for a NON-happy n, the length of the cycle that the
sequence ends in (all non-happy numbers end in the same cycle, of length 8).
Return 0 for a happy number.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your earlier work
int_to_digits = previous(15, "int_to_digits")
new_list = previous(12, "new_list")


def step(n):
    """Sum of the squares of the digits of n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_happy(n):
    """True if the sequence n, step(n), step(step(n)), ... reaches 1."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def happy_below(N):
    """List of the happy numbers in [1, N], increasing."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def cycle_length(n):
    """BONUS: length of the final cycle of a non-happy n; 0 if n is happy."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

int_to_digits = previous(15, "int_to_digits")
new_list = previous(12, "new_list")


def step(n):
    D = int_to_digits(n)
    total = 0
    for i in range(len(D)):
        total = total + D[i] * D[i]
    return total


def is_happy(n):
    seen = new_list(1000, False)
    n = step(n)
    while n != 1 and not seen[n]:
        seen[n] = True
        n = step(n)
    return n == 1


def happy_below(N):
    result = []
    for n in range(1, N + 1):
        if is_happy(n):
            result.append(n)
    return result


def cycle_length(n):
    if is_happy(n):
        return 0
    n = step(n)
    seen = new_list(1000, False)
    while not seen[n]:
        seen[n] = True
        n = step(n)
    start = n
    length = 1
    n = step(n)
    while n != start:
        n = step(n)
        length = length + 1
    return length
'''

TESTS = r'''
step = fn(EX, "step")
is_happy = fn(EX, "is_happy")
happy_below = fn(EX, "happy_below")
cycle_length = fn(EX, "cycle_length")


def test_step():
    eq(step(19), 82)
    eq(step(1), 1)
    eq(step(100), 1)
    eq(step(999), 243)


@pytest.mark.parametrize("n", [1, 7, 10, 13, 19, 23, 28, 31, 100, 986543210])
def test_happy(n):
    eq(is_happy(n), True)


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 11, 20, 89, 145, 999999999])
def test_unhappy(n):
    eq(is_happy(n), False)


def test_happy_below():
    eq(happy_below(1), [1])
    eq(happy_below(30), [1, 7, 10, 13, 19, 23, 28])
    eq(len(happy_below(1000)), 143)


def test_bonus_cycle_length():
    eq(cycle_length(4), 8)
    eq(cycle_length(89), 8)
    eq(cycle_length(2), 8)
    eq(cycle_length(19), 0)
    eq(cycle_length(1), 0)
'''

HINTS = [
    r'''
    step: take the digits of n with int_to_digits and add their squares.
    ''',
    r'''
    is_happy: you need a memory of the values already met. After the first step
    every value is < 1000, so the VALUE can be used as an INDEX in a table of 1000
    booleans (initially all False). Loop: while the value is not 1 and was never
    seen: mark it seen, apply step. At the end: did you stop because of 1?
    ''',
    r'''
    def is_happy(n):
        seen = new_list(1000, False)
        n = step(n)
        while n != 1 and not seen[n]:
            seen[n] = True
            n = step(n)
        return n == 1

    def happy_below(N):
        result = []
        for n in range(1, N + 1):
            if is_happy(n):
                result.append(n)
        return result
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • CYCLE DETECTION with a "seen" table: when a deterministic process (the next
    state depends only on the current one) revisits a state, it will loop forever.
  • Using a value as an index again (ex 12), here to store booleans.
  • Termination argument: finitely many possible states (< 1000) means a loop
    is unavoidable if 1 is not reached.

TRICKS TO KEEP
  • "Have I been here before?" = a table of booleans indexed by the state.
  • There is also a memory-free method (Floyd's tortoise and hare: one pointer
    moves twice as fast as the other, they meet inside any cycle). Look it up!

COMPLEXITY
  • is_happy: O(number of steps x digits), at most ~1000 steps. happy_below: N x that.
'''

TEACHER = dict(
    source="classic (happy numbers); thematic link with cycle questions",
    level=4, minutes=15,
    trains="cycle detection, seen-table, termination argument",
    notes=r'''
Opens the way to ex 30 (flood-fill style marking). Floyd is an excellent enrichment for fast groups.
''',
)
