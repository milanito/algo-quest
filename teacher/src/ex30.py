ID = 30
SLUG = "islands"
TITLE = "Islands in the archive"
CHAPTER = 8

STORY = r'''
Chapter 8: the Forbidden Wing. A flood has covered the Map Room: only isolated
"islands" of shelves stay dry. Ada must send a boat to each island. How many boats?
And how big is the biggest island?
'''

MISSION = r'''
G is a rectangular grid of 0 (water) and 1 (land). Two land cells belong to the same
island if you can go from one to the other by moving UP, DOWN, LEFT or RIGHT (not
diagonally) on land cells. Write (reuse new_matrix, ex 24):

  island_size(G, i, j)   the size of the island containing the cell (i, j) (0 if (i, j) is
                         water). G must be unchanged when you return.
  count_islands(G)       the number of islands. G must be unchanged when you return.
  biggest_island(G)      the size of the largest island (0 if there is no land).

You have no recursion budget for big grids (Python stops at about 1000 nested calls):
use an explicit STACK, a list where you append and pop() the LAST element, and a
"visited" matrix.
'''

EXAMPLES = r'''
>>> G = [[1, 1, 0, 0],
...      [0, 1, 0, 1],
...      [0, 0, 0, 1],
...      [1, 0, 0, 1]]
>>> island_size(G, 0, 0)
3
>>> count_islands(G)
3
>>> biggest_island(G)
3
'''

LINK = r'''
Neighbours and borders (the in_grid idea of ex 27: both coordinates >= 0 and < the sizes; 4 directions now), a matrix of
booleans like the "seen" table of ex 17, and a STACK in the role the recursion would
play. The same skeleton solves mazes, paint-bucket tools and connected components.
'''

TEAM = r'''
Simulate it on paper with the 4x4 example: write the stack content after each step
while exploring the island at (0, 0). In which order are the cells visited? Does the
final answer depend on the order? Where exactly do you mark a cell as visited:
when you push it, or when you pop it? Discuss what goes wrong with the other choice.
'''

SOLO = r'''
BONUS  shortest_path(G, start, goal): the minimum number of moves between two land
cells (4 directions), or -1 if impossible (also -1 if start or goal is water;
start == goal on land gives 0). Replace the stack by a QUEUE (take the
FIRST element with an index, not pop()!): breadth-first search.
'''

ALLOW = []

STARTER = r'''
from algo_quest import previous

# 🔗 your new_matrix from exercise 24
new_matrix = previous(24, "new_matrix")


def island_size(G, i, j):
    """Size of the island containing the land cell (i, j). G is unchanged."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def count_islands(G):
    """Number of islands in G. G is unchanged."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def biggest_island(G):
    """Size of the biggest island, 0 if there is none."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def shortest_path(G, start, goal):
    """BONUS: fewest moves between two land cells, -1 if unreachable."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

new_matrix = previous(24, "new_matrix")


def _explore(G, seen, i, j):
    stack = [(i, j)]
    seen[i][j] = True
    size = 0
    while len(stack) > 0:
        (a, b) = stack.pop()
        size = size + 1
        for (da, db) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            x = a + da
            y = b + db
            if x >= 0 and x < len(G) and y >= 0 and y < len(G[0]) and G[x][y] == 1 and not seen[x][y]:
                seen[x][y] = True
                stack.append((x, y))
    return size


def island_size(G, i, j):
    if G[i][j] == 0:
        return 0
    seen = new_matrix(len(G), len(G[0]), False)
    return _explore(G, seen, i, j)


def count_islands(G):
    seen = new_matrix(len(G), len(G[0]), False)
    count = 0
    for i in range(len(G)):
        for j in range(len(G[0])):
            if G[i][j] == 1 and not seen[i][j]:
                _explore(G, seen, i, j)
                count = count + 1
    return count


def biggest_island(G):
    seen = new_matrix(len(G), len(G[0]), False)
    best = 0
    for i in range(len(G)):
        for j in range(len(G[0])):
            if G[i][j] == 1 and not seen[i][j]:
                s = _explore(G, seen, i, j)
                if s > best:
                    best = s
    return best


def shortest_path(G, start, goal):
    if G[start[0]][start[1]] == 0 or G[goal[0]][goal[1]] == 0:
        return -1
    dist = new_matrix(len(G), len(G[0]), -1)
    queue = [start]
    dist[start[0]][start[1]] = 0
    head = 0
    while head < len(queue):
        (a, b) = queue[head]
        head = head + 1
        if (a, b) == goal:
            return dist[a][b]
        for (da, db) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            x = a + da
            y = b + db
            if x >= 0 and x < len(G) and y >= 0 and y < len(G[0]) and G[x][y] == 1 and dist[x][y] == -1:
                dist[x][y] = dist[a][b] + 1
                queue.append((x, y))
    return -1
'''

TESTS = r'''
import random

island_size = fn(EX, "island_size")
count_islands = fn(EX, "count_islands")
biggest_island = fn(EX, "biggest_island")
shortest_path = fn(EX, "shortest_path")

G = [[1, 1, 0, 0],
     [0, 1, 0, 1],
     [0, 0, 0, 1],
     [1, 0, 0, 1]]


def copy(M):
    return [list(r) for r in M]


def brute_islands(M):
    rows, cols = len(M), len(M[0])
    label = [[0] * cols for _ in range(rows)]
    sizes = []
    for i in range(rows):
        for j in range(cols):
            if M[i][j] == 1 and label[i][j] == 0:
                sizes.append(0)
                todo = [(i, j)]
                label[i][j] = len(sizes)
                while todo:
                    a, b = todo.pop()
                    sizes[-1] += 1
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        x, y = a + da, b + db
                        if 0 <= x < rows and 0 <= y < cols and M[x][y] == 1 and label[x][y] == 0:
                            label[x][y] = len(sizes)
                            todo.append((x, y))
    return sizes


def test_island_size():
    eq(island_size(copy(G), 0, 0), 3)
    eq(island_size(copy(G), 1, 1), 3)
    eq(island_size(copy(G), 1, 3), 3)
    eq(island_size(copy(G), 3, 0), 1)
    eq(island_size(copy(G), 0, 3), 0)   # water


def test_diagonal_is_not_connected():
    D = [[1, 0], [0, 1]]
    eq(count_islands(copy(D)), 2)
    eq(island_size(copy(D), 0, 0), 1)


def test_count_islands():
    eq(count_islands(copy(G)), 3)
    eq(count_islands([[0, 0], [0, 0]]), 0)
    eq(count_islands([[1, 1], [1, 1]]), 1)
    eq(count_islands([[1]]), 1)
    eq(count_islands([[1, 0, 1, 0, 1]]), 3)


def test_biggest_island():
    eq(biggest_island(copy(G)), 3)
    eq(biggest_island([[0]]), 0)
    eq(biggest_island([[1, 0, 1, 1]]), 2)
    eq(biggest_island([[1, 1, 1], [0, 0, 1], [1, 1, 1]]), 7)


def test_grid_is_left_unchanged():
    M = copy(G)
    count_islands(M)
    unchanged(G, M, "grid")
    biggest_island(M)
    unchanged(G, M, "grid")
    island_size(M, 0, 0)
    unchanged(G, M, "grid")


def test_random_grids_against_brute_force():
    rnd = random.Random(30)
    for _ in range(40):
        r, c = rnd.randint(1, 8), rnd.randint(1, 8)
        M = [[1 if rnd.random() < 0.5 else 0 for _ in range(c)] for _ in range(r)]
        sizes = brute_islands(M)
        eq(count_islands(copy(M)), len(sizes))
        eq(biggest_island(copy(M)), max(sizes) if sizes else 0)


def test_big_snake_does_not_blow_the_recursion_limit():
    n = 60
    M = [[1] * n for _ in range(n)]
    eq(island_size(copy(M), 0, 0), n * n)
    eq(biggest_island(copy(M)), n * n)


def test_long_corridor():
    n = 3000
    M = [[1] * n]
    eq(island_size(copy(M), 0, 0), n)


def test_bonus_shortest_path():
    M = [[1, 1, 1],
         [0, 0, 1],
         [1, 1, 1]]
    eq(shortest_path(copy(M), (0, 0), (2, 0)), 6)
    eq(shortest_path(copy(M), (0, 0), (0, 0)), 0)
    eq(shortest_path(copy(G), (0, 0), (3, 0)), -1)
    eq(shortest_path(copy(G), (0, 0), (0, 3)), -1)   # goal is water
    eq(shortest_path(copy(G), (0, 3), (0, 0)), -1)   # start is water
def test_bonus_shortest_path_asymmetric_cases():
    H = [[1, 1, 1],
         [0, 0, 1],
         [1, 1, 1]]
    eq(shortest_path(copy(H), (0, 2), (2, 0)), 4)
    eq(shortest_path(copy(H), (2, 0), (0, 2)), 4)
    eq(shortest_path(copy(H), (0, 0), (0, 1)), 1)
    eq(shortest_path(copy(H), (0, 1), (0, 0)), 1)
    eq(shortest_path(copy(H), (1, 0), (0, 0)), -1)    # start is water, while H[0][1] is land
    eq(shortest_path(copy(H), (0, 0), (1, 0)), -1)    # goal is water, while H[0][1] is land
    eq(shortest_path(copy(H), (1, 1), (0, 0)), -1)

def test_one_row_grid():
    eq(count_islands([[1, 1, 0, 1]]), 2)
    eq(biggest_island([[1, 1, 0, 1]]), 2)
    eq(island_size([[1, 1, 0, 1]], 0, 0), 2)

def test_bonus_shortest_path_one_row():
    eq(shortest_path([[1, 1, 1]], (0, 0), (0, 2)), 2)
    eq(shortest_path([[1, 0, 1]], (0, 0), (0, 2)), -1)

'''

HINTS = [
    r'''
    Exploring one island: keep a "to do" STACK with the cell where you start. While the
    stack is not empty: pop a cell, count it, and push its 4 neighbours that are land
    AND not yet visited. A matrix of booleans (new_matrix(rows, cols, False)) remembers
    what has been visited, so G is never modified.
    ''',
    r'''
    Mark a cell as visited at the moment you PUSH it, not when you pop it: otherwise
    the same cell can be pushed several times by different neighbours.
    count_islands: scan all cells; every time you find a land cell not yet visited,
    that's a NEW island: explore it completely (island_size does that), count one more.
    biggest_island: same scan, keep the biggest size.
    ''',
    r'''
    def _explore(G, seen, i, j):
        stack = [(i, j)]
        seen[i][j] = True
        size = 0
        while len(stack) > 0:
            (a, b) = stack.pop()
            size = size + 1
            for (da, db) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                x = a + da
                y = b + db
                if x >= 0 and x < len(G) and y >= 0 and y < len(G[0]) and G[x][y] == 1 and not seen[x][y]:
                    seen[x][y] = True
                    stack.append((x, y))
        return size
    # count_islands and biggest_island are then two small loops over the grid
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • GRAPH EXPLORATION on a grid: a "to do" container, a "visited" table, and the loop
    "take one, add its unseen neighbours". Stack = depth first, queue = breadth first
    (the bonus), and the bonus gives SHORTEST paths.
  • Replacing recursion by an explicit stack: no depth limit, same logic.
  • Connected components: scanning every cell and starting a new exploration only at
    unvisited land.

TRICKS TO KEEP
  • Mark visited when you ADD to the container: each cell enters at most once.
  • Never modify the input to mark visited cells unless the statement allows it (here:
    a separate matrix keeps the grid intact).
  • Each cell is pushed once and each push examines 4 neighbours: O(rows x cols).

COMPLEXITY
  • O(rows x cols) time and memory.
'''

TEACHER = dict(
    source="classic flood fill / connected components; extends TD2 neighbourhoods",
    level=6, minutes=25,
    trains="explicit stack, visited table, connected components, BFS vs DFS",
    notes=r'''
Tuples as stack items are fine (tuples are in the toolbox). The 3000-long corridor test would break a recursive implementation.
''',
)
