
"""
Breadth-First Search (BFS) algorithm for graph traversal.
"""

from collections import deque
from model.graph import Graph, GraphNode


def bfs(graph: Graph, start_name: str) -> list[str]:
    """
    Perform BFS traversal starting from a given node.
    Returns list of node names in visit order.
    """
    if start_name not in graph.nodes:
        raise ValueError(f"Node '{start_name}' not found.")

    start = graph.nodes[start_name]
    visited: set[GraphNode] = set()
    order: list[str] = []
    queue: deque[GraphNode] = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        current = queue.popleft()
        order.append(current.name)

        for neighbor in graph.adj_list[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def bfs_shortest_path(graph: Graph, start_name: str, end_name: str) -> list[str]:
    """
    Find shortest path in unweighted graph using BFS.
    Returns list of node names representing the path.
    """
    if start_name not in graph.nodes or end_name not in graph.nodes:
        raise ValueError("Nodes not found.")

    start = graph.nodes[start_name]
    end = graph.nodes[end_name]
    visited: set[GraphNode] = {start}
    queue: deque[GraphNode] = deque([start])
    parent: dict[GraphNode, GraphNode | None] = {start: None}

    while queue:
        current = queue.popleft()

        if current == end:
            path = []
            node: GraphNode | None = end
            while node is not None:
                path.append(node.name)
                node = parent[node]
            return path[::-1]

        for neighbor in graph.adj_list[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return []  # No path found
