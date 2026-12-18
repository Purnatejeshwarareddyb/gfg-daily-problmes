import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        INF = float('inf')
        dist = [INF] * (n + 1)
        dist[dest] = 0

        pq = [(0, dest)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u - 1]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        if dist[src] == INF:
            return [-1]

        path = [src]
        curr = src
        while curr != dest:
            next_node = INF
            for v, w in adj[curr - 1]:
                if w + dist[v] == dist[curr] and v < next_node:
                    next_node = v
            path.append(next_node)
            curr = next_node

        return path