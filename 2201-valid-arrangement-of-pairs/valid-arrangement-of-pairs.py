class Solution(object):
    def validArrangement(self, pairs):
        from collections import defaultdict

        adj = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find starting vertex
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Hierholzer's algorithm
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if adj[node]:
                stack.append(adj[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        result = []
        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result