ID = 27
SLUG = "minesweeper"
TITLE = "Dangerous neighbours"
CHAPTER = 7

STORY = r'''
Some shelves of the Map Room are cursed: touch them and the books explode.
Ada marks them with a 1 on the plan. Your job: for every other shelf, announce how
many cursed shelves touch it — sideways or diagonally.
'''

MISSION = r'''
A grid G is a rectangular matrix of 0 (safe) and 1 (cursed). Write:

  in_grid(G, i, j)            True if (i, j) is a valid position of G
                              (works for negative or too-big values too: False!).
  count_neighbours(G, i, j)   number of 1 among the (up to 8) neighbours of (i, j)
                              (the cell (i, j) itself is NOT counted).
  minesweeper(G)              a NEW matrix N of the same size: N[i][j] = -1 if G[i][j]
                              is cursed, otherwise count_neighbours(G, i, j).
'''

EXAMPLES = r'''
>>> G = [[0, 1, 0],
...      [0, 0, 0],
...      [1, 0, 0]]
>>> count_neighbours(G, 1, 1)
2
>>> minesweeper(G)
[[1, -1, 1], [2, 2, 1], [-1, 1, 0]]
>>> in_grid(G, -1, 0)
False
'''

LINK = r'''
new_matrix (ex 24) creates the result. The trick of this exercise — a SAFE test
function in_grid so you never read outside the matrix — is reused by flood fill
(ex 30) and the Game of Life (ex 29).
'''

TEAM = r'''
List the 8 "direction" pairs (di, dj) on paper. Can you enumerate them with two
nested loops instead of writing eight if statements? What value of (di, dj) must be
skipped? Compare your solutions in the group.
'''

SOLO = r'''
BONUS  count_isolated(G): number of cursed cells whose neighbours are ALL safe
(isolated mines). Use count_neighbours.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your new_matrix from exercise 24
new_matrix = previous(24, "new_matrix")


def in_grid(G, i, j):
    """True if (i, j) is inside the grid (negative positions are outside!)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_neighbours(G, i, j):
    """Number of 1 among the (up to 8) neighbours of (i, j)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def minesweeper(G):
    """Matrix of -1 (cursed) or the number of neighbouring cursed cells."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_isolated(G):
    """BONUS: number of cursed cells with no cursed neighbour."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

new_matrix = previous(24, "new_matrix")


def in_grid(G, i, j):
    return i >= 0 and i < len(G) and j >= 0 and j < len(G[0])


def count_neighbours(G, i, j):
    cpt = 0
    for di in range(-1, 2):
        for dj in range(-1, 2):
            if (di != 0 or dj != 0) and in_grid(G, i + di, j + dj):
                cpt = cpt + G[i + di][j + dj]
    return cpt


def minesweeper(G):
    N = new_matrix(len(G), len(G[0]), 0)
    for i in range(len(G)):
        for j in range(len(G[0])):
            if G[i][j] == 1:
                N[i][j] = -1
            else:
                N[i][j] = count_neighbours(G, i, j)
    return N


def count_isolated(G):
    cpt = 0
    for i in range(len(G)):
        for j in range(len(G[0])):
            if G[i][j] == 1 and count_neighbours(G, i, j) == 0:
                cpt = cpt + 1
    return cpt
'''

TESTS = r'''
in_grid = fn(EX, "in_grid")
count_neighbours = fn(EX, "count_neighbours")
minesweeper = fn(EX, "minesweeper")
count_isolated = fn(EX, "count_isolated")

GRID = [[0, 1, 0],
     [0, 0, 0],
     [1, 0, 0]]


def test_in_grid():
    G = [list(r) for r in GRID]
    eq(in_grid(G, 0, 0), True)
    eq(in_grid(G, 2, 2), True)
    eq(in_grid(G, 3, 0), False)
    eq(in_grid(G, 0, 3), False)
    eq(in_grid(G, -1, 0), False)
    eq(in_grid(G, 0, -1), False)
    eq(in_grid([[1, 2, 3, 4]], 0, 3), True)
    eq(in_grid([[1, 2, 3, 4]], 1, 0), False)


def test_negative_index_trap():
    G = [list(r) for r in GRID]
    # Python would read G[-1] silently: the answer must still be False
    eq(in_grid(G, -3, 1), False)


def test_count_neighbours():
    G = [list(r) for r in GRID]
    eq(count_neighbours(G, 1, 1), 2)
    eq(count_neighbours(G, 0, 0), 1)
    eq(count_neighbours(G, 0, 1), 0)
    eq(count_neighbours(G, 2, 2), 0)
    eq(count_neighbours(G, 1, 0), 2)


def test_cell_itself_is_not_counted():
    eq(count_neighbours([[1]], 0, 0), 0)
    eq(count_neighbours([[1, 1], [1, 1]], 0, 0), 3)


def test_corner_edge_and_centre():
    full = [[1] * 3 for _ in range(3)]
    eq(count_neighbours(full, 0, 0), 3)
    eq(count_neighbours(full, 0, 1), 5)
    eq(count_neighbours(full, 1, 1), 8)


def test_minesweeper():
    G = [list(r) for r in GRID]
    eq(minesweeper(G), [[1, -1, 1], [2, 2, 1], [-1, 1, 0]])
    eq(minesweeper([[0]]), [[0]])
    eq(minesweeper([[1]]), [[-1]])
    eq(minesweeper([[0, 0, 1]]), [[0, 1, -1]])


def test_input_not_modified_and_new_matrix():
    H = [[0, 1], [1, 0]]
    R = minesweeper(H)
    unchanged([[0, 1], [1, 0]], H)
    check(R is not H, "minesweeper must return a NEW matrix")


def test_bonus_count_isolated():
    G = [list(r) for r in GRID]
    eq(count_isolated(G), 2)
    eq(count_isolated([[1, 1], [0, 0]]), 0)
    eq(count_isolated([[1, 0, 1]]), 2)
    eq(count_isolated([[0]]), 0)
'''

HINTS = [
    r'''
    in_grid: both coordinates must be >= 0 AND smaller than the dimension. Don't count
    on Python to raise an error: a NEGATIVE index is silently accepted by lists!
    ''',
    r'''
    count_neighbours: two loops, di and dj going from -1 to 1 (range(-1, 2)). Skip the
    pair (0, 0). For every other pair, if in_grid(G, i + di, j + dj), add that cell.
    ''',
    r'''
    def in_grid(G, i, j):
        return i >= 0 and i < len(G) and j >= 0 and j < len(G[0])

    def count_neighbours(G, i, j):
        cpt = 0
        for di in range(-1, 2):
            for dj in range(-1, 2):
                if (di != 0 or dj != 0) and in_grid(G, i + di, j + dj):
                    cpt = cpt + G[i + di][j + dj]
        return cpt
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • BORDERS: a dedicated in_grid test removes all the special cases for the first
    row, the last row, the corners... one function, no 8 separate cases.
  • DIRECTION ARRAYS replaced by two tiny loops over di and dj.
  • The negative-index trap (again): G[-1] is the LAST row in Python, no error.
    In the exam a missing "i >= 0" test gives silently wrong answers.

TRICKS TO KEEP
  • Count with the cell values: because cursed = 1 and safe = 0, adding the cell
    counts it. Use this only when the encoding allows it.
  • The same neighbour loop is the core of Game of Life, flood fill, image filters...

COMPLEXITY
  • count_neighbours: O(1) (at most 8 cells). minesweeper: O(rows x cols).
'''

TEACHER = dict(
    source="TD2 matrices / exam grid-neighbour questions",
    level=4, minutes=15,
    trains="border handling, neighbour enumeration, negative-index trap",
    notes=r'''
Test named test_negative_index_trap catches students who only check upper bounds.
''',
)
