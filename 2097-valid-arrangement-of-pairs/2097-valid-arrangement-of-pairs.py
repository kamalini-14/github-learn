
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = {}
        indegree = {}
        outdegree = {}

        # Build adjacency list
        for u, v in pairs:
            graph.setdefault(u, []).append(v)

            outdegree[u] = outdegree.get(u, 0) + 1
            indegree[v] = indegree.get(v, 0) + 1

        # Find starting node
        start = pairs[0][0]

        for node in graph:
            if outdegree.get(node, 0) - indegree.get(node, 0) == 1:
                start = node
                break

        # DFS using stack
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph.get(node):
                nxt = graph[node].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())

        # Reverse the path
        path.reverse()

        # Convert nodes into pairs
        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
