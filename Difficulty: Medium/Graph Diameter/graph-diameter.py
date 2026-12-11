from collections import deque


class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)
        if n <= 1:
            return 0

        def bfs(start: int) -> tuple[int, int]:
            dist = [-1] * n
            dist[start] = 0
            queue = deque([start])

            farthest_node = start
            max_dist = 0

            while queue:
                curr = queue.popleft()
                curr_dist = dist[curr]
                if curr_dist > max_dist:
                    max_dist = curr_dist
                    farthest_node = curr

                for nxt in adj[curr]:
                    if dist[nxt] == -1:
                        dist[nxt] = curr_dist + 1
                        queue.append(nxt)

            return farthest_node, max_dist

        u, _ = bfs(0)
        _, diam = bfs(u)
        return diam