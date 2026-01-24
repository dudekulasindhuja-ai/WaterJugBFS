from collections import deque

CAP_A = 4
CAP_B = 3

def bfs_solution():
    start = (0, 0)
    queue = deque([[start]])
    visited = set([start])

    while queue:
        path = queue.popleft()
        a, b = path[-1]

        if a == 2:
            return path

        next_states = [
            (4, b),                 # Fill A
            (a, 3),                 # Fill B
            (0, b),                 # Empty A
            (a, 0),                 # Empty B
            (a - min(a, 3 - b), b + min(a, 3 - b)),  # Pour A → B
            (a + min(b, 4 - a), b - min(b, 4 - a))   # Pour B → A
        ]

        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append(path + [state])

    return []
