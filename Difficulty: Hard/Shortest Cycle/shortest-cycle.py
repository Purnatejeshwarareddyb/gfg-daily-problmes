from collections import deque


class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        ans = float("inf")

        for start in range(n):
            dist = [-1] * n
            parent = [-1] * n
            dist[start] = 0
            queue = deque([start])

            while queue:
                u = queue.popleft()

                # Any cycle formed via u will have at least 2 * dist[u] + 1 edges
                if 2 * dist[u] >= ans:
                    continue

                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        queue.append(v)
                    elif parent[u] != v:
                        cycle_len = dist[u] + dist[v] + 1
                        if cycle_len < ans:
                            ans = cycle_len

        return -1 if ans == float("inf") else int(ans)