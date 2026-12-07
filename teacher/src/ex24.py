ID = 24
SLUG = "matrices"
TITLE = "Grids of books"
CHAPTER = 7

STORY = r'''
Chapter 7: the Map Room. Algoria's archive is a grid: rows of shelves, columns of
shelves. Ada hands you a blank floor plan: "Build me any grid I ask for, and
learn to turn it around."
'''

MISSION = r'''
A matrix is a list of rows; every row is a list of the same length. M[i][j] is the
cell on row i, column j. Write:

  new_matrix(rows, cols, val)   a NEW matrix, rows x cols, every cell equal to val.
                                Every row must be a DIFFERENT list! (use new_list)
  identity(n)                   the n x n matrix with 1 on the diagonal and 0 elsewhere.
  transpose(M)                  a NEW matrix T with T[j][i] = M[i][j]. M is a non-empty
                                rectangular matrix (at least one row and one column).
  is_symmetric(M)               True if M is square and M[i][j] == M[j][i] for all i, j.
'''

EXAMPLES = r'''
>>> new_matrix(2, 3, 0)
[[0, 0, 0], [0, 0, 0]]
>>> identity(3)
[[1, 0, 0], [0, 1, 0], [0, 0, 1]]
>>> transpose([[1, 2, 3], [4, 5, 6]])
[[1, 4], [2, 5], [3, 6]]
>>> is_symmetric([[1, 2], [2, 5]])
True
'''

LINK = r'''
new_list (ex 12) builds each row; the "famous bug" announced in its debrief is
tested here. Everything in Chapter 7 uses these four tools.
'''

TEAM = r'''
Why is  M = [[0, 0, 0]] repeated 3 times (the same row object, three times) a
trap? Draw boxes and arrows for what M[0][0] = 1 modifies. Then: for a rows x cols
matrix, what are the dimensions of its transpose and how many cells move?
'''

SOLO = r'''
BONUS  rotate_right(M): a NEW matrix, M turned 90 degrees clockwise.
[[1,2,3],[4,5,6]] becomes [[4,1],[5,2],[6,3]]. Hint: transpose, then reverse every row.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your new_list from exercise 12
new_list = previous(12, "new_list")


def new_matrix(rows, cols, val):
    """A rows x cols matrix filled with val, every row a different list."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def identity(n):
    """n x n identity matrix."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def transpose(M):
    """New matrix T with T[j][i] = M[i][j]."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_symmetric(M):
    """True if M is square and symmetric."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def rotate_right(M):
    """BONUS: M rotated 90 degrees clockwise, as a new matrix."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

new_list = previous(12, "new_list")


def new_matrix(rows, cols, val):
    M = []
    for i in range(rows):
        M.append(new_list(cols, val))
    return M


def identity(n):
    M = new_matrix(n, n, 0)
    for i in range(n):
        M[i][i] = 1
    return M


def transpose(M):
    T = new_matrix(len(M[0]), len(M), 0)
    for i in range(len(M)):
        for j in range(len(M[0])):
            T[j][i] = M[i][j]
    return T


def is_symmetric(M):
    if len(M) != len(M[0]):
        return False
    for i in range(len(M)):
        for j in range(i + 1, len(M)):
            if M[i][j] != M[j][i]:
                return False
    return True


def rotate_right(M):
    rows = len(M)
    cols = len(M[0])
    R = new_matrix(cols, rows, 0)
    for i in range(rows):
        for j in range(cols):
            R[j][rows - 1 - i] = M[i][j]
    return R
'''

TESTS = r'''
new_matrix = fn(EX, "new_matrix")
identity = fn(EX, "identity")
transpose = fn(EX, "transpose")
is_symmetric = fn(EX, "is_symmetric")
rotate_right = fn(EX, "rotate_right")


def test_new_matrix_shape_and_values():
    eq(new_matrix(2, 3, 0), [[0, 0, 0], [0, 0, 0]])
    eq(new_matrix(1, 1, 7), [[7]])
    eq(new_matrix(3, 1, "x"), [["x"], ["x"], ["x"]])
    eq(new_matrix(0, 3, 0), [])


def test_rows_are_independent_lists():
    M = new_matrix(3, 3, 0)
    M[0][0] = 1
    eq(M, [[1, 0, 0], [0, 0, 0], [0, 0, 0]], "setting M[0][0] must not change the other rows!")
    check(M[0] is not M[1] and M[1] is not M[2], "every row must be a DIFFERENT list")


def test_identity():
    eq(identity(1), [[1]])
    eq(identity(3), [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    eq(identity(0), [])
    M = identity(4)
    M[1][1] = 9
    eq(M[2][2], 1)


def test_transpose():
    eq(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
    eq(transpose([[1, 2, 3]]), [[1], [2], [3]])
    eq(transpose([[1], [2]]), [[1, 2]])
    eq(transpose([[5]]), [[5]])


def test_transpose_twice_is_identity_operation():
    M = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
    eq(transpose(transpose(M)), M)


def test_transpose_keeps_input():
    M = [[1, 2], [3, 4]]
    transpose(M)
    unchanged([[1, 2], [3, 4]], M)


def test_is_symmetric():
    eq(is_symmetric([[1, 2], [2, 5]]), True)
    eq(is_symmetric([[1, 2], [3, 5]]), False)
    eq(is_symmetric([[7]]), True)
    eq(is_symmetric([[1, 2, 3], [2, 5, 6]]), False)
    eq(is_symmetric([[1, 2], [2, 5], [3, 6]]), False)
    eq(is_symmetric([[1, 2, 3], [4, 5, 6]]), False)
    eq(is_symmetric([[1, 2, 3], [2, 5, 6], [3, 6, 9]]), True)
    eq(is_symmetric(identity(5)), True)


def test_bonus_rotate_right():
    eq(rotate_right([[1, 2, 3], [4, 5, 6]]), [[4, 1], [5, 2], [6, 3]])
    eq(rotate_right([[1, 2], [3, 4]]), [[3, 1], [4, 2]])
    eq(rotate_right([[9]]), [[9]])
'''

HINTS = [
    r'''
    new_matrix: start with an empty list M. For each of the `rows` rows, append a
    brand-new row created with new_list(cols, val). Never append the same row twice.
    identity: a matrix of zeros, then put 1 on every M[i][i].
    ''',
    r'''
    transpose: the result has len(M[0]) rows and len(M) columns. Two nested loops
    over i (rows of M) and j (columns of M): T[j][i] = M[i][j].
    is_symmetric: check squareness first; then compare M[i][j] and M[j][i] only for
    j > i (every pair once).
    ''',
    r'''
    def new_matrix(rows, cols, val):
        M = []
        for i in range(rows):
            M.append(new_list(cols, val))
        return M

    def transpose(M):
        T = new_matrix(len(M[0]), len(M), 0)
        for i in range(len(M)):
            for j in range(len(M[0])):
                T[j][i] = M[i][j]
        return T
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Matrices as lists of lists; the two indices M[i][j] (row first, then column).
  • ALIASING: `[row] * 3` or appending the same row object gives three names for ONE
    list. Always build each row separately.
  • Nested loops and the double index trick T[j][i] = M[i][j].

TRICKS TO KEEP
  • When you only need half of the matrix (symmetric check), start the inner loop
    at i + 1: half the work and no comparison of a cell with itself.
  • rotate_right = transpose + reverse of every row: composing simple operations
    beats writing the index formula directly.

COMPLEXITY
  • All O(rows x cols), the size of the matrix.
'''

TEACHER = dict(
    source="TD2 matrices (creation, transposition, symmetry)",
    level=3, minutes=15,
    trains="matrix creation, aliasing bug, nested loops, double indexing",
    notes=r'''
Aliasing test (rows independent) is the one that fails for [[0]*c]*r-style solutions; the message mentions it explicitly.
''',
)
