def dfs(graph, vertex, visited):
    if vertex not in visited:
        print(vertex, end=" ")
        visited.add(vertex)

        for neighbour in graph[vertex]:
            dfs(graph, neighbour, visited)


# Create a graph
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

visited = set()

print("DFS Traversal:")
dfs(graph, 0, visited)