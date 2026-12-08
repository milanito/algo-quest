import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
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
