import heapq

def dijkstra(graph, start, goal):
    queue = [(0, start, [])]
    visited = set()

    while queue:
        (cost, node, path) = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        path = path + [node]

        if node == goal:
            return cost, path

        for neighbor in graph[node]:
            heapq.heappush(queue, (cost + graph[node][neighbor], neighbor, path))

    return float("inf"), []