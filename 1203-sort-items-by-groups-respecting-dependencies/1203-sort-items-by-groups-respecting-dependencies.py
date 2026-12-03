class Solution:
    def _topoSort(self, graph: List[List[int]], inDegree: List[int]) -> List[int]:
        count = len(graph)
        q = deque(i for i in range(count) if inDegree[i] == 0)
        order: List[int] = []

        while q:
            curr = q.popleft()
            order.append(curr)
            for neighbor in graph[curr]:
                inDegree[neighbor] -= 1
                if inDegree[neighbor] == 0:
                    q.append(neighbor)

        return order if len(order) == count else []

    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        groupCount = m
        for i in range(n):
            if group[i] == -1:
                group[i] = groupCount
                groupCount += 1

        itemGraph: List[List[int]] = [[] for _ in range(n)]
        groupGraph: List[List[int]] = [[] for _ in range(groupCount)]
        itemInDegree = [0] * n
        groupInDegree = [0] * groupCount

        for i in range(n):
            toGroup = group[i]
            for prev in beforeItems[i]:
                itemGraph[prev].append(i)
                itemInDegree[i] += 1

                fromGroup = group[prev]
                if fromGroup != toGroup:
                    groupGraph[fromGroup].append(toGroup)
                    groupInDegree[toGroup] += 1

        groupOrder = self._topoSort(groupGraph, groupInDegree)
        itemOrder = self._topoSort(itemGraph, itemInDegree)

        if not groupOrder or not itemOrder:
            return []

        groupedItems: List[List[int]] = [[] for _ in range(groupCount)]
        for item in itemOrder:
            groupedItems[group[item]].append(item)

        ans: List[int] = []
        for g in groupOrder:
            ans.extend(groupedItems[g])

        return ans