distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(distance)

start = 0

visited = [False] * n

visited[start] = True

path = [start]

total_distance = 0

for i in range(n - 1):

    nearest = -1
    min_distance = float('inf')

    for city in range(n):

        if not visited[city] and distance[start][city] < min_distance:
            min_distance = distance[start][city]
            nearest = city

    total_distance += min_distance
    start = nearest

    visited[start] = True
    path.append(start)

total_distance += distance[start][path[0]]
path.append(path[0])

print("Best Path:", path)
print("Total Distance:", total_distance)