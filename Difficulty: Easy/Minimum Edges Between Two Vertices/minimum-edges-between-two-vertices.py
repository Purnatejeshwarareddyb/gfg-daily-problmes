class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 0
        n = len(adj)
        visited = [False] * n
        queue = [u]
        visited[u] = True
        front = 0
        distance = 0
        while front < len(queue):
            level_size = len(queue) - front
            distance += 1
            for _ in range(level_size):
                curr = queue[front]
                front += 1
                for nxt in adj[curr]:
                    if nxt == v:
                        return distance
                    if not visited[nxt]:
                        visited[nxt] = True
                        queue.append(nxt)
        return -1