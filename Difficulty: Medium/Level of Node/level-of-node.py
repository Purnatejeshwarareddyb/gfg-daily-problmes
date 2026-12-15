from collections import deque

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        n = len(adj)
        if x < 0 or x >= n:
            return -1
        if x == 0:
            return 0

        visited = [False] * n
        visited[0] = True
        queue = deque([(0, 0)])  # (vertex, level)

        while queue:
            node, level = queue.popleft()

            for neighbor in adj[node]:
                if neighbor == x:
                    return level + 1
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append((neighbor, level + 1))

        return -1