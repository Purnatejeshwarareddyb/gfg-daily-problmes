from collections import defaultdict
import sys

sys.setrecursionlimit(10**6)


class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev_adj = [[] for _ in range(n + 1)]

        for u, v in gates:
            adj[u].append(v)
            rev_adj[v].append(u)

        visited = [False] * (n + 1)
        order = []

        def dfs1(node: int) -> None:
            visited[node] = True
            for nxt in adj[node]:
                if not visited[nxt]:
                    dfs1(nxt)
            order.append(node)

        for i in range(1, n + 1):
            if not visited[i]:
                dfs1(i)

        scc_id = [-1] * (n + 1)
        scc_sizes = []

        def dfs2(node: int, cid: int) -> int:
            scc_id[node] = cid
            size = 1
            for nxt in rev_adj[node]:
                if scc_id[nxt] == -1:
                    size += dfs2(nxt, cid)
            return size

        current_scc = 0
        for node in reversed(order):
            if scc_id[node] == -1:
                comp_size = dfs2(node, current_scc)
                scc_sizes.append(comp_size)
                current_scc += 1

        out_deg = [0] * current_scc
        for u, v in gates:
            cu, cv = scc_id[u], scc_id[v]
            if cu != cv:
                out_deg[cu] += 1

        sink_sccs = [cid for cid, deg in enumerate(out_deg) if deg == 0]

        if len(sink_sccs) == 1:
            return scc_sizes[sink_sccs[0]]
        return 0