class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        if src == dst:
            return 0

        INF = float("inf")
        dist = [INF] * V
        dist[src] = 0

        # At most k intermediate nodes => at most k + 1 edges
        for _ in range(k + 1):
            temp = dist[:]
            for u, v, w in edges:
                if dist[u] != INF and dist[u] + w < temp[v]:
                    temp[v] = dist[u] + w
            dist = temp

        return -1 if dist[dst] == INF else dist[dst]