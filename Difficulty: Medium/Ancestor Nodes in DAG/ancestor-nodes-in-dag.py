from collections import deque


class Solution:

  def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
    n = len(adj)
    in_degree = [0] * n
    for u in range(n):
      for v in adj[u]:
        in_degree[v] += 1

    ancestors = [set() for _ in range(n)]
    queue = deque([i for i in range(n) if in_degree[i] == 0])

    while queue:
      u = queue.popleft()
      for v in adj[u]:
        ancestors[v].add(u)
        ancestors[v].update(ancestors[u])
        in_degree[v] -= 1
        if in_degree[v] == 0:
          queue.append(v)

    return [sorted(ancestors[i]) for i in range(n)]