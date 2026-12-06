from collections import defaultdict


class Solution:

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        # Find the starting node: if an Eulerian path exists (not just a circuit),
        # one node has out_degree[u] - in_degree[u] == 1.
        start = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start = node
                break

        path = []
        stack = [start]

        # Hierholzer's algorithm (post-order edge collection)
        while stack:
            curr = stack[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                stack.append(nxt)
            else:
                # Dead end: pop node and record the incoming edge in reverse
                stack.pop()
                if stack:
                    path.append([stack[-1], curr])

        path.reverse()
        return path