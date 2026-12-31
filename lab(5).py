#(5)Implement BFS to find the shortest path between locations in an unweighted city road network.
from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
def bfs(start, goal):
    queue = deque([[start]])
    visited = set()
    while queue:
        path = queue.popleft()
        city = path[-1]
        if city == goal:
            return path
        if city not in visited:
            visited.add(city)
            for neighbour in graph[city]:
                new_path = path + [neighbour]
                queue.append(new_path)
    return None
start = input("Enter starting location: ").upper()
goal = input("Enter destination: ").upper()
path = bfs(start, goal)
if path:
    print("Shortest path:", " -> ".join(path))
    print("Number of roads:", len(path) - 1)
else:
    print("No path found")
