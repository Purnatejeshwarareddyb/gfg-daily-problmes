from collections import deque


class Solution:

    def isEulerCircuit(self, adj):
        n = len(adj)

        # Find a starting vertex that has at least one edge
        start = -1
        for i in range(n):
            if len(adj[i]) > 0:
                start = i
                break

        # A graph with no edges has an Eulerian circuit trivially
        if start == -1:
            return 2

        # Check connectivity across all vertices with degree > 0
        visited = [False] * n
        queue = deque([start])
        visited[start] = True

        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    queue.append(v)

        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0

        # Count vertices with odd degree
        odd_degree_count = sum(1 for neighbors in adj if len(neighbors) % 2 == 1)

        if odd_degree_count == 0:
            return 2
        if odd_degree_count == 2:
            return 1
        return 0