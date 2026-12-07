ID = 26
SLUG = "spiral"
TITLE = "Round and round"
CHAPTER = 7

STORY = r'''
A visitor wants to read every shelf of the Map Room in the most scenic order: along
the outer wall, then the next ring, and so on towards the centre. A spiral!
'''

MISSION = r'''
M is a rectangular matrix with at least 1 row and 1 column. Write:

  spiral_order(M)       the list of all the elements read in clockwise spiral order,
                        starting at M[0][0] going right.
  spiral_matrix(rows, cols)  the rows x cols matrix containing 1, 2, 3, ... written along
                        the same clockwise spiral (it is the INVERSE operation).
  ring_sum(M, k)        the sum of the k-th ring of a SQUARE matrix (k = 0 is the
                        outer ring). Use ring borders only, never a cell twice.
'''

EXAMPLES = r'''
>>> spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
[1, 2, 3, 6, 9, 8, 7, 4, 5]
>>> spiral_order([[1, 2, 3, 4]])
[1, 2, 3, 4]
>>> spiral_matrix(3, 4)
[[1, 2, 3, 4], [10, 11, 12, 5], [9, 8, 7, 6]]
>>> ring_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1)
5
'''

LINK = r'''
Same matrix tools (ex 24, new_matrix), with a new twist: you walk in a pattern with
four DIRECTIONS and the boundaries shrink as you go (like the zones of partition,
ex 23, which shrank toward the middle).
'''

TEAM = r'''
Trace the spiral on a 4x5 grid with a pencil. What are the four "boundaries" and
how does each one change after a side is finished? Divide the work: who writes the
top side, the right side, the bottom side, the left side? What special case
appears when only one row (or column) is left?
'''

SOLO = r'''
BONUS  spiral_positions(rows, cols): the list of the (row, col) pairs of a rows x cols grid in
clockwise spiral order, starting with (0, 0). Once you have it, spiral_order and spiral_matrix
become two tiny loops: refactor them to use it (one walking function, two jobs).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your new_matrix from exercise 24
new_matrix = previous(24, "new_matrix")


def spiral_order(M):
    """All elements of M in clockwise spiral order."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def spiral_matrix(rows, cols):
    """Matrix rows x cols filled with 1, 2, 3... along the clockwise spiral."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def ring_sum(M, k):
    """Sum of ring k (k = 0 is the outer ring) of the square matrix M."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def spiral_positions(rows, cols):
    """BONUS: the (row, col) pairs of a rows x cols grid, in clockwise spiral order."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

new_matrix = previous(24, "new_matrix")


def spiral_positions(rows, cols):
    result = []
    top = 0
    bottom = rows - 1
    left = 0
    right = cols - 1
    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            result.append((top, j))
        for i in range(top + 1, bottom + 1):
            result.append((i, right))
        if top < bottom:
            for j in range(right - 1, left - 1, -1):
                result.append((bottom, j))
        if left < right:
            for i in range(bottom - 1, top, -1):
                result.append((i, left))
        top = top + 1
        bottom = bottom - 1
        left = left + 1
        right = right - 1
    return result


def spiral_order(M):
    result = []
    P = spiral_positions(len(M), len(M[0]))
    for k in range(len(P)):
        (i, j) = P[k]
        result.append(M[i][j])
    return result


def spiral_matrix(rows, cols):
    M = new_matrix(rows, cols, 0)
    P = spiral_positions(rows, cols)
    for k in range(len(P)):
        (i, j) = P[k]
        M[i][j] = k + 1
    return M


def ring_sum(M, k):
    n = len(M)
    lo = k
    hi = n - 1 - k
    if lo > hi:
        return 0
    if lo == hi:
        return M[lo][lo]
    total = 0
    for j in range(lo, hi + 1):
        total = total + M[lo][j] + M[hi][j]
    for i in range(lo + 1, hi):
        total = total + M[i][lo] + M[i][hi]
    return total
'''

TESTS = r'''
spiral_order = fn(EX, "spiral_order")
spiral_matrix = fn(EX, "spiral_matrix")
spiral_positions = fn(EX, "spiral_positions")
ring_sum = fn(EX, "ring_sum")


def test_spiral_square():
    eq(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5])
    eq(spiral_order([[1, 2], [3, 4]]), [1, 2, 4, 3])
    eq(spiral_order([[7]]), [7])


def test_spiral_single_row_or_column():
    eq(spiral_order([[1, 2, 3, 4]]), [1, 2, 3, 4])
    eq(spiral_order([[1], [2], [3]]), [1, 2, 3])


def test_spiral_rectangles():
    eq(spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])
    eq(spiral_order([[1, 2], [3, 4], [5, 6], [7, 8]]), [1, 2, 4, 6, 8, 7, 5, 3])
    eq(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]), [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8])


def test_each_cell_is_read_once():
    M = [[i * 7 + j for j in range(7)] for i in range(5)]
    R = spiral_order(M)
    eq(len(R), 35)
    eq(sorted(R), list(range(35)))


def test_spiral_matrix():
    eq(spiral_matrix(3, 4), [[1, 2, 3, 4], [10, 11, 12, 5], [9, 8, 7, 6]])
    eq(spiral_matrix(1, 1), [[1]])
    eq(spiral_matrix(1, 3), [[1, 2, 3]])
    eq(spiral_matrix(3, 1), [[1], [2], [3]])
    eq(spiral_matrix(3, 3), [[1, 2, 3], [8, 9, 4], [7, 6, 5]])


def test_spiral_is_the_inverse_operation():
    for (r, c) in [(2, 5), (4, 4), (5, 3), (6, 1)]:
        eq(spiral_order(spiral_matrix(r, c)), list(range(1, r * c + 1)))


def test_ring_sum():
    M = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    eq(ring_sum(M, 0), 40)
    eq(ring_sum(M, 1), 5)
    M4 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    eq(ring_sum(M4, 0), 102)
    eq(ring_sum(M4, 1), 34)
    eq(ring_sum([[3]], 0), 3)
    eq(ring_sum([[1, 2], [3, 4]], 0), 10)

def test_bonus_spiral_positions():
    eq(spiral_positions(1, 1), [(0, 0)])
    eq(spiral_positions(2, 3), [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0)])
    eq(spiral_positions(3, 1), [(0, 0), (1, 0), (2, 0)])
    eq(len(spiral_positions(5, 4)), 20)
    eq(spiral_positions(3, 3)[8], (1, 1))
def test_ring_sum_beyond_the_centre():
    eq(ring_sum([[1, 2], [3, 4]], 1), 0)
    eq(ring_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2), 0)

'''

HINTS = [
    r'''
    Keep four boundaries: top, bottom, left, right (the rows / columns not yet read).
    Repeat while top <= bottom and left <= right: read the top row left to right, the
    right column top to bottom, the bottom row right to left, the left column bottom to
    top; then shrink all four boundaries by one.
    ''',
    r'''
    Careful with the last ring: if only ONE row remains (top == bottom) the "bottom row
    read backwards" would read the same cells again; same for a single column (left ==
    right). Guard the third and fourth sides with `if top < bottom` / `if left < right`.
    For spiral_matrix: the same walk, but write 1, 2, 3... into a new matrix (new_matrix)
    instead of reading the cells.
    ''',
    r'''
    def spiral_order(M):
        result = []
        top = 0
        bottom = len(M) - 1
        left = 0
        right = len(M[0]) - 1
        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                result.append(M[top][j])
            for i in range(top + 1, bottom + 1):
                result.append(M[i][right])
            if top < bottom:
                for j in range(right - 1, left - 1, -1):
                    result.append(M[bottom][j])
            if left < right:
                for i in range(bottom - 1, top, -1):
                    result.append(M[i][left])
            top = top + 1
            bottom = bottom - 1
            left = left + 1
            right = right - 1
        return result
    # spiral_matrix: the same walk, but WRITE 1, 2, 3... into a new matrix instead of reading.
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • BOUNDARY variables that shrink: the structure is "while there is still a
    rectangle left, peel one layer".
  • Directional walking with ranges that go forward AND backward:
    range(a, b, -1) — mind the excluded end.
  • Separating WALKING from DOING: positions first, then use them for two opposite jobs.

TRICKS TO KEEP
  • Degenerate cases (a single row or a single column) are where spiral code breaks.
    Test 1x1, 1xn, nx1 first.
  • Peeling layers is a loop invariant: "everything outside [top..bottom] x
    [left..right] has already been read".

COMPLEXITY
  • O(rows x cols): every cell visited exactly once.
'''

TEACHER = dict(
    source="classic matrix traversals; TD2 diagonal/ring walks",
    level=5, minutes=22,
    trains="shrinking boundaries, directions, degenerate cases",
    notes=r'''
Check the single-row/column tests: that's where duplicates in the output appear.
''',
)
