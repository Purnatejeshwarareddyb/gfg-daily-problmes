class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        finish_stack = []

        # Step 1: DFS on original graph to record finish order
        def dfs_order(node):
            visited[node] = True
            for nxt in adj[node]:
                if not visited[nxt]:
                    dfs_order(nxt)
            finish_stack.append(node)

        for i in range(n):
            if not visited[i]:
                dfs_order(i)

        # Step 2: Build transposed (reversed-edge) graph
        adj_rev = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                adj_rev[v].append(u)

        # Step 3: DFS on reversed graph in reverse-finish order
        visited = [False] * n

        def dfs_collect(node):
            visited[node] = True
            for nxt in adj_rev[node]:
                if not visited[nxt]:
                    dfs_collect(nxt)

        scc_count = 0
        while finish_stack:
            node = finish_stack.pop()
            if not visited[node]:
                dfs_collect(node)
                scc_count += 1

        return scc_count