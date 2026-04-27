def dls(graph, node, goal, depth, visited):
    print(node, end=" ")

    if node == goal:
        return True

    if depth <= 0:
        return False

    visited.add(node)

    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            if dls(graph, neighbor, goal, depth - 1, visited):
                return True

    return False


def iddfs(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        print(f"\nDepth Level {depth}: ", end="")
        visited = set()
        if dls(graph, start, goal, depth, visited):
            print("\nGoal found at depth", depth)
            return True

    print("\nGoal not found within max depth")
    return False
graph = {}
n = int(input("Enter number of nodes: "))

for _ in range(n):
    node = input("Enter node: ")
    neighbors = input(f"Enter neighbors of {node} (space-separated): ").split()
    graph[node] = neighbors

start = input("Enter start node: ")
goal = input("Enter goal node: ")
max_depth = int(input("Enter maximum depth: "))
iddfs(graph, start, goal, max_depth)