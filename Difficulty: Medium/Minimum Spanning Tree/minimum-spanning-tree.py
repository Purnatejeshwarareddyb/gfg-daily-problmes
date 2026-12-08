import heapq


class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        v = len(adj)
        visited = [False] * v
        # Min-heap stores tuples of (edge_weight, vertex)
        min_heap = [(0, 0)]
        mst_weight = 0
        edges_used = 0

        while min_heap and edges_used < v:
            weight, u = heapq.heappop(min_heap)

            if visited[u]:
                continue

            visited[u] = True
            mst_weight += weight
            edges_used += 1

            for neighbor, edge_w in adj[u]:
                if not visited[neighbor]:
                    heapq.heappush(min_heap, (edge_w, neighbor))

        return mst_weight