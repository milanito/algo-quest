ID = 25
SLUG = "magic_square"
TITLE = "The magic floor"
CHAPTER = 7

STORY = r'''
In the centre of the Map Room, a legendary floor made of square tiles: each tile
carries a number and, they say, all rows, all columns and both diagonals sum to
the same magic number. Prove the legend true — or false.
'''

MISSION = r'''
M is a square n x n matrix of integers (n >= 1). Write:

  row_sum(M, i)       the sum of row i.
  col_sum(M, j)       the sum of column j.
  diagonals(M)        the pair (main, anti): main = M[0][0] + M[1][1] + ...,
                      anti = M[0][n-1] + M[1][n-2] + ...
  is_magic(M)         True if all the rows, all the columns and the two diagonals have
                      the SAME sum. (Do NOT require different numbers.)
  is_perfect_magic(M) True if is_magic(M) AND the cells contain exactly the numbers
                      1, 2, ..., n*n, each once. (Use a table: histogram(L, size) from ex 12 wants a FLAT list: first copy the
                      n*n cells of the matrix into one list with two nested loops. Check that every
                      value is between 1 and n*n BEFORE building the table.)
'''

EXAMPLES = r'''
>>> M = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
>>> row_sum(M, 0), col_sum(M, 0)
(15, 15)
>>> diagonals(M)
(15, 15)
>>> is_magic(M)
True
>>> is_perfect_magic([[2, 2, 2], [2, 2, 2], [2, 2, 2]])
False
'''

LINK = r'''
Row sums reuse the "sum" loop of the first chapters, column sums need the
transposed point of view (ex 24), and "each number once" is a histogram (ex 12).
'''

TEAM = r'''
Before coding: how many sums must you compare for an n x n square? Is there a way to
avoid computing the same sum twice? Share: one person per direction (rows,
columns, diagonals) and agree on a function for each.
'''

SOLO = r'''
BONUS  magic_constant(n): the sum every row must have in a perfect magic square of size
n, WITHOUT building any square (add 1 + 2 + ... + n*n, then divide by n with an INTEGER division, //).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your histogram from exercise 12
histogram = previous(12, "histogram")


def row_sum(M, i):
    """Sum of row i."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def col_sum(M, j):
    """Sum of column j."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def diagonals(M):
    """(sum of main diagonal, sum of anti-diagonal)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_magic(M):
    """All rows, columns and both diagonals have the same sum."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_perfect_magic(M):
    """Magic AND contains each of 1..n*n exactly once."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def magic_constant(n):
    """BONUS: row sum of a perfect magic square of size n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

histogram = previous(12, "histogram")


def row_sum(M, i):
    total = 0
    for j in range(len(M[i])):
        total = total + M[i][j]
    return total


def col_sum(M, j):
    total = 0
    for i in range(len(M)):
        total = total + M[i][j]
    return total


def diagonals(M):
    n = len(M)
    main = 0
    anti = 0
    for i in range(n):
        main = main + M[i][i]
        anti = anti + M[i][n - 1 - i]
    return (main, anti)


def is_magic(M):
    (main, anti) = diagonals(M)
    if main != anti:
        return False
    for k in range(len(M)):
        if row_sum(M, k) != main or col_sum(M, k) != main:
            return False
    return True


def is_perfect_magic(M):
    n = len(M)
    values = []
    for i in range(n):
        for j in range(n):
            if M[i][j] < 1 or M[i][j] > n * n:
                return False
            values.append(M[i][j])
    H = histogram(values, n * n + 1)
    for v in range(1, n * n + 1):
        if H[v] != 1:
            return False
    return is_magic(M)


def magic_constant(n):
    total = 0
    for v in range(1, n * n + 1):
        total = total + v
    return total // n
'''

TESTS = r'''
row_sum = fn(EX, "row_sum")
col_sum = fn(EX, "col_sum")
diagonals = fn(EX, "diagonals")
is_magic = fn(EX, "is_magic")
is_perfect_magic = fn(EX, "is_perfect_magic")
magic_constant = fn(EX, "magic_constant")

LUO = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
DURER = [[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]]


def test_row_and_col_sums():
    eq(row_sum(LUO, 0), 15)
    eq(row_sum([[1, 2, 3], [4, 5, 6], [7, 8, 10]], 2), 25)
    eq(col_sum([[1, 2, 3], [4, 5, 6], [7, 8, 10]], 2), 19)
    eq(col_sum([[5]], 0), 5)


def test_diagonals():
    eq(diagonals(LUO), (15, 15))
    eq(diagonals([[1, 2], [3, 4]]), (5, 5))
    eq(diagonals([[1, 2, 3], [4, 5, 6], [7, 8, 10]]), (16, 15))
    eq(diagonals([[7]]), (7, 7))


def test_is_magic():
    eq(is_magic(LUO), True)
    eq(is_magic(DURER), True)
    eq(is_magic([[2, 2], [2, 2]]), True)
    eq(is_magic([[1]]), True)
    eq(is_magic([[2, 7, 6], [9, 5, 1], [4, 8, 3]]), False)
    eq(is_magic([[1, 2], [3, 4]]), False)


def test_is_magic_catches_each_kind_of_error():
    # rows and columns all equal 6, both diagonals wrong
    eq(is_magic([[1, 2, 3], [3, 1, 2], [2, 3, 1]]), False)
    # rows and columns all equal 6, main diagonal 6 but anti-diagonal 9
    eq(is_magic([[1, 2, 3], [2, 3, 1], [3, 1, 2]]), False)
    # rows and columns all equal 6, main diagonal 9 but anti-diagonal 6
    eq(is_magic([[3, 2, 1], [1, 3, 2], [2, 1, 3]]), False)
    # rows all equal 6, diagonals 6 and 6, but the columns are wrong
    eq(is_magic([[1, 2, 3], [1, 2, 3], [1, 2, 3]]), False)
    # columns all equal 6, diagonals 6 and 6, but the rows are wrong
    eq(is_magic([[1, 1, 1], [2, 2, 2], [3, 3, 3]]), False)
    # rows and columns all equal 2, but both diagonals equal 4
    eq(is_magic([[1, 0, 1], [0, 2, 0], [1, 0, 1]]), False)


def test_is_perfect_magic():
    eq(is_perfect_magic(LUO), True)
    eq(is_perfect_magic(DURER), True)
    eq(is_perfect_magic([[2, 2, 2], [2, 2, 2], [2, 2, 2]]), False)
    eq(is_perfect_magic([[1]]), True)
    eq(is_perfect_magic([[2, 7, 6], [9, 5, 1], [4, 3, 9]]), False)
    eq(is_perfect_magic([[0, 5, 10], [5, 5, 5], [10, 5, 0]]), False)
    # a permutation of 1..4 that is NOT magic
    eq(is_perfect_magic([[1, 2], [3, 4]]), False)
    # magic, right total n*n*(n*n+1)/2, every value in range... but values repeated
    eq(is_perfect_magic([[5, 5, 5], [5, 5, 5], [5, 5, 5]]), False)
    eq(is_perfect_magic([[16, 3, 2, 13], [3, 10, 11, 10], [11, 6, 7, 10], [4, 15, 14, 1]]), False)
    # out-of-range values must be refused, not crash or wrap around
    eq(is_perfect_magic([[0]]), False)
    eq(is_perfect_magic([[2]]), False)
    eq(is_perfect_magic([[-1]]), False)


def test_matrix_not_modified():
    M = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    is_perfect_magic(M)
    unchanged([[2, 7, 6], [9, 5, 1], [4, 3, 8]], M)


def test_bonus_magic_constant():
    eq(magic_constant(1), 1)
    eq(magic_constant(3), 15)
    eq(magic_constant(4), 34)
    eq(magic_constant(5), 65)
    check(type(magic_constant(3)) is int, "magic_constant must return an integer (15), not a float (15.0): use // for the division")
'''

HINTS = [
    r'''
    row_sum walks along a row: M[i][0], M[i][1], ... col_sum walks down a column:
    M[0][j], M[1][j], ... The diagonals use ONE loop on i: M[i][i] and M[i][n-1-i].
    ''',
    r'''
    is_magic: take the main diagonal sum as the reference. If the anti-diagonal differs,
    answer False. Then compare the sum of every row AND every column with the
    reference. One loop on k with row_sum(M, k) and col_sum(M, k) is enough.
    is_perfect_magic: first gather all the cells in a list (checking 1 <= value <= n*n),
    take a histogram of size n*n + 1, check every counter from 1 to n*n is exactly 1.
    ''',
    r'''
    def diagonals(M):
        n = len(M)
        main = 0
        anti = 0
        for i in range(n):
            main = main + M[i][i]
            anti = anti + M[i][n - 1 - i]
        return (main, anti)

    def is_magic(M):
        (main, anti) = diagonals(M)
        if main != anti:
            return False
        for k in range(len(M)):
            if row_sum(M, k) != main or col_sum(M, k) != main:
                return False
        return True
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Walking a matrix in three ways: along a row, down a column, along a diagonal.
    The only thing that changes is how the indices depend on the loop variable.
  • Decomposing a big question into small functions, each testable alone.
  • Early exit in a double check, then a reference value (the main diagonal).

TRICKS TO KEEP
  • Anti-diagonal: the cell of row i is at column n-1-i. Draw a 3x3 to check.
  • "Each value exactly once" = histogram where every counter is 1. Check the value
    range FIRST, or the histogram will index out of the table.

COMPLEXITY
  • is_magic: O(n²) (each cell is read about twice). Not O(n³): row_sum and
    col_sum are called n times each, and cost n each.
'''

TEACHER = dict(
    source="TD2 matrices (rows / columns / diagonals, magic squares)",
    level=4, minutes=18,
    trains="matrix traversal patterns, decomposition, histogram reuse",
    notes=r'''
Classic exam question family. Tests include a square with right diagonals but wrong columns, to catch partial checks.
''',
)
