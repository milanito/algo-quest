ID = 31
SLUG = "stack_or_queue"
TITLE = "The mysterious container"
CHAPTER = 8

STORY = r'''
Ada found a black box in the Forbidden Wing. Things go in, things come out, but she
has lost the manual. Is it a STACK (last in, first out), a QUEUE (first in, first
out), neither... or both? Only the log of its operations survives.
'''

MISSION = r'''
The log is a list of operations. Each operation is a tuple:
   ("in", v)    the value v goes into the box
   ("out", v)   the value v comes out of the box
Initially the box is empty. All the values that go in are DIFFERENT, and every "out"
returns a value that is currently in the box.

  simulate_stack(log)    simulate a STACK (the value that comes out is the LAST one put in
                         that is still inside). Return True if every ("out", v) of the log
                         is consistent with this behaviour, False otherwise.
  simulate_queue(log)    the same for a QUEUE (the FIRST one put in that is still inside).
  classify(log)          one of the strings "stack", "queue", "both", "neither" for the
                         behaviour compatible with the log.
  (empty-box rule: a log is invalid if an "out" happens when nothing was inside; you can
   assume that never happens.)
'''

EXAMPLES = r'''
>>> classify([("in", 1), ("in", 2), ("out", 2), ("out", 1)])
'stack'
>>> classify([("in", 1), ("in", 2), ("out", 1), ("out", 2)])
'queue'
>>> classify([("in", 1), ("out", 1), ("in", 2), ("out", 2)])
'both'
>>> classify([("in", 1), ("in", 2), ("in", 3), ("out", 2), ("out", 1), ("out", 3)])
'neither'
'''

LINK = r'''
In ex 30 you USED a stack (append / pop) and a queue (index + advance). Now you
IMPLEMENT their behaviour yourself and compare it to a log. You also practise
reading a specification with tuples: the same tuples (a, b) you already use for
positions.
'''

TEAM = r'''
This is an exam-style question: "write an algorithm that tells whether a
box behaves like a stack, a queue, or both". On paper, which logs are compatible with
BOTH? Is there a log compatible with a queue but NOT with a stack? Find all the logs
of length 4 that give "both". Then split: one person codes the stack check, one the
queue check, then merge into classify.
'''

SOLO = r'''
BONUS  min_on_top(log): while simulating a stack, return the smallest value that was
EVER on top of the stack after an operation (None if the stack is never non-empty). Don't scan the
stack to find the minimum at each step.
'''

ALLOW = []

STARTER = r'''
def simulate_stack(log):
    """True if every 'out' removes the last value put in (LIFO)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def simulate_queue(log):
    """True if every 'out' removes the first value put in (FIFO)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def classify(log):
    """'stack', 'queue', 'both' or 'neither'."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def min_on_top(log):
    """BONUS: smallest value ever seen on top of the simulated stack, None if never."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def simulate_stack(log):
    stack = []
    for k in range(len(log)):
        (op, v) = log[k]
        if op == "in":
            stack.append(v)
        else:
            if len(stack) == 0 or stack.pop() != v:
                return False
    return True


def simulate_queue(log):
    queue = []
    head = 0
    for k in range(len(log)):
        (op, v) = log[k]
        if op == "in":
            queue.append(v)
        else:
            if head >= len(queue) or queue[head] != v:
                return False
            head = head + 1
    return True


def classify(log):
    s = simulate_stack(log)
    q = simulate_queue(log)
    if s and q:
        return "both"
    if s:
        return "stack"
    if q:
        return "queue"
    return "neither"


def min_on_top(log):
    stack = []
    best = None
    for k in range(len(log)):
        (op, v) = log[k]
        if op == "in":
            stack.append(v)
        else:
            stack.pop()
        if len(stack) > 0:
            top = stack[len(stack) - 1]
            if best is None or top < best:
                best = top
    return best
'''

TESTS = r'''
import random

simulate_stack = fn(EX, "simulate_stack")
simulate_queue = fn(EX, "simulate_queue")
classify = fn(EX, "classify")
min_on_top = fn(EX, "min_on_top")

S = [("in", 1), ("in", 2), ("out", 2), ("out", 1)]
Q = [("in", 1), ("in", 2), ("out", 1), ("out", 2)]
B = [("in", 1), ("out", 1), ("in", 2), ("out", 2)]
N = [("in", 1), ("in", 2), ("in", 3), ("out", 2), ("out", 1), ("out", 3)]


def test_classify_examples():
    eq(classify(S), "stack")
    eq(classify(Q), "queue")
    eq(classify(B), "both")
    eq(classify(N), "neither")


def test_empty_log_and_only_inputs():
    eq(classify([]), "both")
    eq(classify([("in", 1), ("in", 2)]), "both")
    eq(simulate_stack([]), True)
    eq(simulate_queue([]), True)


def test_stack_simulation():
    eq(simulate_stack(S), True)
    eq(simulate_stack(Q), False)
    eq(simulate_stack(B), True)
    eq(simulate_stack(N), False)


def test_queue_simulation():
    eq(simulate_queue(S), False)
    eq(simulate_queue(Q), True)
    eq(simulate_queue(B), True)
    eq(simulate_queue(N), False)


def test_interleaved():
    L = [("in", 1), ("in", 2), ("out", 2), ("in", 3), ("out", 3), ("out", 1)]
    eq(classify(L), "stack")
    L2 = [("in", 1), ("in", 2), ("out", 1), ("in", 3), ("out", 2), ("out", 3)]
    eq(classify(L2), "queue")


def test_a_queue_only_log_needs_two_items_inside():
    # with a single item inside at any time, both behaviours agree
    L = [("in", 5), ("out", 5), ("in", 6), ("out", 6), ("in", 7), ("out", 7)]
    eq(classify(L), "both")


def test_long_logs():
    n = 40000
    log = [("in", i) for i in range(n)] + [("out", i) for i in range(n)]
    eq(classify(log), "queue")
    log = [("in", i) for i in range(n)] + [("out", n - 1 - i) for i in range(n)]
    eq(classify(log), "stack")


def test_random_logs_against_reference():
    rnd = random.Random(31)
    for _ in range(80):
        log, inside, nxt = [], [], 0
        for _ in range(rnd.randint(0, 14)):
            if inside and rnd.random() < 0.5:
                v = rnd.choice(inside)
                inside.remove(v)
                log.append(("out", v))
            else:
                log.append(("in", nxt))
                inside.append(nxt)
                nxt += 1
        st, qu, a, b = [], [], True, True
        for op, v in log:
            if op == "in":
                st.append(v)
                qu.append(v)
            else:
                if not st or st.pop() != v:
                    a = False
                    break
        st2, qu2 = [], []
        for op, v in log:
            if op == "in":
                qu2.append(v)
            else:
                if not qu2 or qu2.pop(0) != v:
                    b = False
                    break
        expected = "both" if a and b else "stack" if a else "queue" if b else "neither"
        eq(classify(list(log)), expected)


def test_log_not_modified():
    log = list(S)
    classify(log)
    unchanged(S, log)


def test_bonus_min_on_top():
    eq(min_on_top([]), None)
    eq(min_on_top([("in", 5), ("in", 3), ("out", 3), ("out", 5)]), 3)
    eq(min_on_top([("in", 5), ("in", 9), ("out", 9)]), 5)
    eq(min_on_top([("in", 4), ("out", 4)]), 4)
def test_queue_does_not_remove_from_the_front():
    check(not pops_with_argument(EX, "simulate_queue"),
          "simulate_queue must not use pop(0): keep a `head` index instead (and pop(0) is O(n))")

'''

HINTS = [
    r'''
    Simulate the box with a real list. For the STACK: "in" is append, "out" is pop()
    (removes the LAST element): the popped value must equal the value in the log.
    ''',
    r'''
    For the QUEUE you need the FIRST element still inside. Don't remove cells from the
    front of a list (it is slow and no tool in your toolbox does it): keep an index
    `head` of the oldest value still inside; an "out" compares with queue[head] then
    moves head forward.
    ''',
    r'''
    def simulate_stack(log):
        stack = []
        for k in range(len(log)):
            (op, v) = log[k]
            if op == "in":
                stack.append(v)
            else:
                if len(stack) == 0 or stack.pop() != v:
                    return False
        return True

    def classify(log):
        s = simulate_stack(log)
        q = simulate_queue(log)
        if s and q:
            return "both"
        if s:
            return "stack"
        if q:
            return "queue"
        return "neither"
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • TWO ABSTRACT DATA TYPES with different rules: LIFO (stack) and FIFO (queue), each
    simulated by a list with the right access pattern.
  • Queue without removal: a list and a moving `head` index: O(1) per operation.
  • Unpacking tuples: (op, v) = log[k].
  • Reading a log: replay the events and verify each against the model.

TRICKS TO KEEP
  • Classification by two independent checks, then combine the booleans: simpler
    and safer than one tangled loop.
  • "both" happens when LIFO and FIFO agree on every "out", for example when at most
    one value is inside whenever something comes out. The smallest logs that separate
    the two behaviours need two values inside followed by an "out".

COMPLEXITY
  • O(length of the log) for each check.
'''

TEACHER = dict(
    source="exam (Info-sup, 'stack or queue' log question) — adapted",
    level=5, minutes=18,
    trains="stack and queue as lists, head index, tuple unpacking, classification",
    notes=r'''
Queue-by-head-index matters: pop(0) is not allowed in the toolbox and would also be O(n); the 40000-element tests catch slow versions.
''',
)
