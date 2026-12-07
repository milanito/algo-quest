ID = 29
SLUG = "life"
TITLE = "The living library"
CHAPTER = 7

STORY = r'''
At night, the books of the Map Room come alive. Each shelf holds a living book (1)
or a dead one (0). At dawn all shelves update AT THE SAME TIME, following three
simple laws. Will the library flourish... or fall silent?
'''

MISSION = r'''
G is a rectangular grid of 0 (dead) and 1 (alive). The cells outside the grid are
considered DEAD. One generation transforms G into a new grid N:

  • a living cell with 2 or 3 living neighbours stays alive,
  • a living cell with any other number of neighbours dies,
  • a dead cell with EXACTLY 3 living neighbours becomes alive.

Write (reuse count_neighbours from ex 27 and new_matrix from ex 24):

  next_generation(G)         the NEW grid after one generation. G is not modified!
  evolve(G, n)               the grid after n generations (n >= 0).
  population(G)              the number of living cells.
  is_stable(G)               True if next_generation(G) gives back exactly G (compare the cells with loops).
'''

EXAMPLES = r'''
>>> blinker = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
>>> next_generation(blinker)
[[0, 1, 0], [0, 1, 0], [0, 1, 0]]
>>> evolve(blinker, 2)
[[0, 0, 0], [1, 1, 1], [0, 0, 0]]
>>> population(blinker)
3
>>> is_stable([[1, 1], [1, 1]])
True
'''

LINK = r'''
count_neighbours (ex 27) is the whole difficulty: if you wrote it well, the rest is
easy. The new difficulty is "simultaneous update": you must NOT modify the grid while
you are still reading it. new_matrix (ex 24) gives you the second grid.
'''

TEAM = r'''
Take a 3x3 sheet and play a few generations by hand on the blinker and on the block
(2x2 full). Why does updating the cells ONE BY ONE in the same grid give a
wrong result? Find an example with two neighbouring cells where it matters.
'''

SOLO = r'''
BONUS  period(G, limit): the smallest p in [1, limit] where evolve(G, p) gives back exactly G (compare cell by cell!), or 0 if
none. (The blinker has period 2, the block period 1.)
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your earlier work
count_neighbours = previous(27, "count_neighbours")
new_matrix = previous(24, "new_matrix")


def next_generation(G):
    """New grid after one generation. G is unchanged."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def evolve(G, n):
    """Grid after n generations."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def population(G):
    """Number of living cells."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_stable(G):
    """True if one generation does not change G."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def period(G, limit):
    """BONUS: smallest p in [1, limit] with evolve(G, p) == G, else 0."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

count_neighbours = previous(27, "count_neighbours")
new_matrix = previous(24, "new_matrix")


def next_generation(G):
    N = new_matrix(len(G), len(G[0]), 0)
    for i in range(len(G)):
        for j in range(len(G[0])):
            c = count_neighbours(G, i, j)
            if G[i][j] == 1 and (c == 2 or c == 3):
                N[i][j] = 1
            elif G[i][j] == 0 and c == 3:
                N[i][j] = 1
    return N


def evolve(G, n):
    for _ in range(n):
        G = next_generation(G)
    return G


def population(G):
    total = 0
    for i in range(len(G)):
        for j in range(len(G[0])):
            total = total + G[i][j]
    return total


def _same(A, B):
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def is_stable(G):
    return _same(G, next_generation(G))


def period(G, limit):
    H = G
    for p in range(1, limit + 1):
        H = next_generation(H)
        if _same(G, H):
            return p
    return 0
'''

TESTS = r'''
next_generation = fn(EX, "next_generation")
evolve = fn(EX, "evolve")
population = fn(EX, "population")
is_stable = fn(EX, "is_stable")
period = fn(EX, "period")

BLINK_H = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
BLINK_V = [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
BLOCK = [[1, 1], [1, 1]]
GLIDER = [[0, 1, 0, 0, 0],
          [0, 0, 1, 0, 0],
          [1, 1, 1, 0, 0],
          [0, 0, 0, 0, 0],
          [0, 0, 0, 0, 0]]


def test_blinker():
    G = [list(r) for r in BLINK_H]
    R = next_generation(G)
    unchanged(BLINK_H, G)  # first of all: the input must not be modified
    eq(R, BLINK_V)
    eq(next_generation(BLINK_V), BLINK_H)


def test_block_is_stable():
    eq(next_generation(BLOCK), BLOCK)


def test_everything_dies_when_alone():
    eq(next_generation([[1, 0], [0, 0]]), [[0, 0], [0, 0]])
    eq(next_generation([[1]]), [[0]])


def test_birth_with_exactly_three():
    eq(next_generation([[1, 1], [1, 0]]), [[1, 1], [1, 1]])


def test_overcrowding():
    full = [[1] * 3 for _ in range(3)]
    eq(next_generation(full), [[1, 0, 1], [0, 0, 0], [1, 0, 1]])


def test_input_is_not_modified():
    G = [list(r) for r in GLIDER]
    next_generation(G)
    unchanged(GLIDER, G)


def test_returns_new_rows():
    G = [list(r) for r in BLOCK]
    N = next_generation(G)
    N[0][0] = 7
    eq(G, BLOCK, "the result must not share rows with the input")


def test_glider_moves():
    after4 = evolve([list(r) for r in GLIDER], 4)
    eq(after4, [[0, 0, 0, 0, 0],
                [0, 0, 1, 0, 0],
                [0, 0, 0, 1, 0],
                [0, 1, 1, 1, 0],
                [0, 0, 0, 0, 0]])


def test_evolve_zero_generations():
    eq(evolve(BLINK_H, 0), BLINK_H)
    eq(evolve(BLINK_H, 2), BLINK_H)
    eq(evolve(BLINK_H, 3), BLINK_V)


def test_population():
    eq(population(GLIDER), 5)
    eq(population([[0, 0], [0, 0]]), 0)
    eq(population(BLOCK), 4)


def test_is_stable():
    eq(is_stable(BLOCK), True)
    eq(is_stable(BLINK_H), False)
    eq(is_stable([[0, 0], [0, 0]]), True)


def test_bonus_period():
    eq(period(BLINK_H, 5), 2)
    eq(period(BLOCK, 5), 1)
    eq(period(BLINK_H, 2), 2)
    eq(period(BLINK_H, 1), 0)
    eq(period([[1, 0], [0, 0]], 5), 0)
def test_one_row_and_non_square_grids():
    eq(next_generation([[1, 1, 1]]), [[0, 1, 0]])
    eq(next_generation([[0, 1, 0]]), [[0, 0, 0]])
    eq(next_generation([[1, 1, 0, 0], [1, 1, 0, 0]]), [[1, 1, 0, 0], [1, 1, 0, 0]])
    eq(population([[1, 0, 1, 1]]), 3)

def test_is_stable_one_row():
    eq(is_stable([[1, 1, 1]]), False)
    eq(is_stable([[0, 0, 0]]), True)
    eq(is_stable([[1, 1, 1], [1, 1, 1]]), False)

'''

HINTS = [
    r'''
    Two grids: G (read only!) and a brand new N. For every cell of G, compute its
    number of living neighbours c with count_neighbours, decide the NEXT state of that
    cell, and write it into N — never into G.
    ''',
    r'''
    Rule table:
        G[i][j] == 1 :  N[i][j] = 1 if c is 2 or 3, else 0
        G[i][j] == 0 :  N[i][j] = 1 if c is exactly 3, else 0
    N starts as new_matrix(rows, cols, 0), so you only have to write the 1s.
    evolve: call next_generation n times in a loop and keep the latest grid.
    ''',
    r'''
    def next_generation(G):
        N = new_matrix(len(G), len(G[0]), 0)
        for i in range(len(G)):
            for j in range(len(G[0])):
                c = count_neighbours(G, i, j)
                if G[i][j] == 1 and (c == 2 or c == 3):
                    N[i][j] = 1
                elif G[i][j] == 0 and c == 3:
                    N[i][j] = 1
        return N

    def evolve(G, n):
        for _ in range(n):
            G = next_generation(G)
        return G
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • DOUBLE BUFFERING: compute the next state from a frozen copy of the current state.
    The same principle powers simulations, image filters, and physics engines.
  • Composition of THREE previous exercises (ex 12 → 24 → 27) into a famous
    simulation. A good library of small functions makes big programs short.
  • Evolution loops: `for _ in range(n)` when the counter is not needed.

TRICKS TO KEEP
  • When a rule says "all at once", separate READING from WRITING: two structures.
  • Test with known patterns (blinker, block, glider): a few well-chosen examples
    validate a complicated rule much better than random grids.

COMPLEXITY
  • One generation: O(rows x cols x 8). n generations: n times that.
'''

TEACHER = dict(
    source="classic Game of Life; builds on TD2 grid neighbourhood",
    level=5, minutes=20,
    trains="double buffering, composition, test by known patterns",
    notes=r'''
Fun moment of the series. Students who modify the grid in place get the "glider" test wrong first.
''',
)
