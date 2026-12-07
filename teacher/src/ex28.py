ID = 28
SLUG = "staircase"
TITLE = "The staircase search"
CHAPTER = 7

STORY = r'''
The Map Room has a special sorted archive: in every row the books grow in number
from left to right, and in every column they grow from top to bottom. Ada wants one
specific number — without visiting the whole hall.
'''

MISSION = r'''
M is a matrix whose rows are sorted increasingly (left to right) AND whose columns are
sorted increasingly (top to bottom). Values may repeat. M has at least 1 row and 1 column. Write:

  search_rows(M, x)     True if x is in M, using binary_search (ex 20: binary_search(L, x) returns
                        True or False) on every row.
                        (The "good" solution: about rows x log2(cols) reads.)
  search_matrix(M, x)   True if x is in M, reading AT MOST rows + cols + 4 cells in total
                        (a Spy is watching your cells!). Start from a corner...
  count_less(M, x)      the number of cells of M strictly smaller than x, with at most
                        rows + cols + 4 cell reads.
'''

EXAMPLES = r'''
>>> M = [[1, 4, 7, 11],
...      [2, 5, 8, 12],
...      [3, 6, 9, 16],
...      [10, 13, 14, 17]]
>>> search_matrix(M, 5)
True
>>> search_matrix(M, 15)
False
>>> count_less(M, 8)
7
'''

LINK = r'''
binary_search (ex 20) searches one sorted row. But the matrix is sorted in TWO
directions: with the right starting corner, every comparison eliminates a whole row
or a whole column. Compare the two approaches!
'''

TEAM = r'''
Take the top-right corner. If it is bigger than x, what can you say about its whole
column? If it is smaller than x, about its whole row? Draw the path of the search for
x = 5 and x = 15 in the example matrix. Why would the top-LEFT corner not work?
'''

SOLO = r'''
BONUS  kth_in_matrix(M, k): the k-th smallest value (k = 1 is the smallest) of such a
matrix, using binary search on the VALUE together with count_less (ex 20 technique).
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your binary_search from exercise 20
binary_search = previous(20, "binary_search")


def search_rows(M, x):
    """True if x is in M: binary search on every row."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def search_matrix(M, x):
    """True if x is in M: staircase walk, at most rows + cols reads."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_less(M, x):
    """Number of cells < x, at most rows + cols + 4 reads."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def kth_in_matrix(M, k):
    """BONUS: k-th smallest value (k = 1 is the smallest)."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

binary_search = previous(20, "binary_search")


def search_rows(M, x):
    for i in range(len(M)):
        if binary_search(M[i], x):
            return True
    return False


def search_matrix(M, x):
    i = 0
    j = len(M[0]) - 1
    while i < len(M) and j >= 0:
        if M[i][j] == x:
            return True
        if M[i][j] > x:
            j = j - 1
        else:
            i = i + 1
    return False


def count_less(M, x):
    rows = len(M)
    i = 0
    j = len(M[0]) - 1
    total = 0
    while i < rows and j >= 0:
        if M[i][j] < x:
            total = total + j + 1
            i = i + 1
        else:
            j = j - 1
    return total


def kth_in_matrix(M, k):
    low = M[0][0]
    high = M[len(M) - 1][len(M[0]) - 1]
    while low < high:
        mid = (low + high) // 2
        if count_less(M, mid + 1) >= k:
            high = mid
        else:
            low = mid + 1
    return low
'''

TESTS = r'''
import random

search_rows = fn(EX, "search_rows")
search_matrix = fn(EX, "search_matrix")
count_less = fn(EX, "count_less")
kth_in_matrix = fn(EX, "kth_in_matrix")

M = [[1, 4, 7, 11],
     [2, 5, 8, 12],
     [3, 6, 9, 16],
     [10, 13, 14, 17]]


def spy_matrix(rows):
    S = [Spy(r) for r in rows]
    return S


def reads(S):
    return sum(r.reads for r in S)


def test_search_rows_correct():
    for row in M:
        for x in row:
            eq(search_rows(M, x), True)
    for x in (0, 15, 18, 100):
        eq(search_rows(M, x), False)


def test_search_matrix_correct():
    for row in M:
        for x in row:
            eq(search_matrix(M, x), True)
    for x in (0, 15, 18, 100, 12 + 0.5):
        eq(search_matrix(M, x), False)


def test_search_matrix_small_shapes():
    eq(search_matrix([[5]], 5), True)
    eq(search_matrix([[5]], 6), False)
    eq(search_matrix([[1, 2, 3]], 3), True)
    eq(search_matrix([[1], [2], [3]], 0), False)


def test_search_matrix_reads_only_rows_plus_cols():
    n = 200
    G = [[i + j for j in range(n)] for i in range(n)]
    S = spy_matrix(G)
    eq(search_matrix(S, 2 * n), False)
    fits(reads(S), 2 * n + 4, "cells read")
    S = spy_matrix(G)
    eq(search_matrix(S, n), True)
    fits(reads(S), 2 * n + 4, "cells read")


def test_random_matrices():
    rnd = random.Random(28)
    for _ in range(60):
        r, c = rnd.randint(1, 6), rnd.randint(1, 6)
        G = [[0] * c for _ in range(r)]
        for i in range(r):
            for j in range(c):
                up = G[i - 1][j] if i else 0
                left = G[i][j - 1] if j else 0
                G[i][j] = max(up, left) + rnd.randint(0, 3)
        x = rnd.randint(0, G[r - 1][c - 1] + 2)
        flat = [v for row in G for v in row]
        eq(search_matrix([list(rw) for rw in G], x), x in flat)
        eq(count_less([list(rw) for rw in G], x), len([v for v in flat if v < x]))


def test_count_less_examples():
    eq(count_less(M, 8), 7)
    eq(count_less(M, 1), 0)
    eq(count_less(M, 100), 16)
    eq(count_less(M, 12), 11)


def test_count_less_reads():
    n = 150
    G = [[i + j for j in range(n)] for i in range(n)]
    S = spy_matrix(G)
    count_less(S, n)
    fits(reads(S), 2 * n + 4, "cells read")


def test_bonus_kth_in_matrix():
    flat = sorted(v for row in M for v in row)
    for k in range(1, 17):
        eq(kth_in_matrix(M, k), flat[k - 1])
def test_search_rows_uses_binary_search_on_each_row():
    rows, cols = 8, 4096
    G = [Spy([i + j for j in range(cols)]) for i in range(rows)]
    eq(search_rows(G, 10 ** 9), False)
    total = sum(r.reads for r in G)
    fits(total, rows * (2 * 13 + 6), "cells read (about log2(cols) per row)",
         "search_rows must call binary_search(row, x) on each row (about log2(cols) reads per row), not scan the rows.")

def test_one_row_and_one_column():
    ROW = [[1, 3, 5, 7]]
    COL = [[1], [3], [5], [7]]
    for X in (ROW, COL):
        eq(search_matrix(X, 5), True)
        eq(search_matrix(X, 4), False)
        eq(search_rows(X, 7), True)
        eq(search_rows(X, 0), False)
        eq(count_less(X, 5), 2)
        eq(count_less(X, 100), 4)

def test_bonus_kth_one_row_or_column():
    eq(kth_in_matrix([[1, 3, 5, 7]], 3), 5)
    eq(kth_in_matrix([[1], [3], [5], [7]], 4), 7)
    eq(kth_in_matrix([[1, 3, 5, 7]], 1), 1)

'''

HINTS = [
    r'''
    search_rows is the easy one: for each row, ask binary_search.
    For the staircase, start in the TOP-RIGHT corner: i = 0, j = last column.
    ''',
    r'''
    Compare x with M[i][j]:
      • equal : found.
      • M[i][j] > x : every cell BELOW in column j is even bigger — throw column j away: j = j - 1.
      • M[i][j] < x : every cell to the LEFT in row i is even smaller — throw row i away: i = i + 1.
    Stop when i leaves the matrix or j becomes negative. Each turn removes one row or
    one column: at most rows + cols turns.
    ''',
    r'''
    def search_matrix(M, x):
        i = 0
        j = len(M[0]) - 1
        while i < len(M) and j >= 0:
            if M[i][j] == x:
                return True
            if M[i][j] > x:
                j = j - 1
            else:
                i = i + 1
        return False

    def count_less(M, x):
        i = 0
        j = len(M[0]) - 1
        total = 0
        while i < len(M) and j >= 0:
            if M[i][j] < x:
                total = total + j + 1     # the whole left part of row i is < x
                i = i + 1
            else:
                j = j - 1
        return total
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • ELIMINATION: each comparison discards a whole row or a whole column. No
    cell is looked at twice. Your path is a "staircase".
  • Choosing the right starting corner: top-right (or bottom-left) gives you a
    decision in both directions, top-left gives you none (everything is bigger).
  • Reusing the same walk to COUNT instead of search: when the corner is smaller than
    x, the entire left part of the row counts in one go.

TRICKS TO KEEP
  • Whenever data is ordered in two directions, look for the corner where one
    comparison reduces the problem in a unique way.
  • rows x log(cols) vs rows + cols: neither always wins! For a matrix with 4 rows and
    1000 columns, binary search per row (4 x 10) is cheaper than the staircase (1004).

COMPLEXITY
  • search_matrix: O(rows + cols). search_rows: O(rows log cols).
'''

TEACHER = dict(
    source="classic; Info-sup sorted-matrix exercise",
    level=6, minutes=22,
    trains="elimination argument, corner choice, comparing two algorithms",
    notes=r'''
Reads are instrumented through a list of Spy rows (matrix of Spy lists), tests accept any correct walk of at most rows+cols+4 reads.
''',
)
