from collections import deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create item and group graphs
        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort of items
        def topoSort(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) != len(indegree):
                return []

            return result

        # Sort groups
        groupOrder = topoSort(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topoSort(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        # Collect sorted items group-wise
        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        answer = []

        for g in groupOrder:
            answer.extend(groupItems[g])

        return answer